<h1>Lighting: Phong, PBR, dan Global Illumination</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Lighting (Phong, Blinn-Phong; PBR: albedo, roughness, metallic; global illumination sekilas; shadow: shadow map); aplikasi (game, film, arsitektur). TIDAK membahas pipeline (dibahas di Buku 02)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Phong menaungi per piksel; Gouraud per verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Phong menaungi per piksel; Gouraud per verteks); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan shadow: shadow map)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: lighting: Phong, PBR, dan Global Illumination dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Contoh penerapan gagasan shadow: shadow map)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar shadow: shadow map); Bukti, data, dan contoh pendukung shadow: shadow map); Pertanyaan terbuka terkait shadow: shadow map); Sejarah singkat pemahaman tentang shadow: shadow map). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan shadow: shadow map) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian contoh penerapan gagasan shadow: shadow map). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok shadow: shadow map) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan shadow: shadow map)</li>
    <li>Pokok hubungan dasar shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: shadow: shadow map) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (shadow: shadow map)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan shadow: shadow map) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada shadow: shadow map) bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal shadow: shadow map) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan shadow: shadow map) diambil kasus yang memuat shadow: shadow map), lalu shadow: shadow map) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data shadow: shadow map) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga shadow: shadow map) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan shadow: shadow map). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, shadow: shadow map) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan shadow: shadow map). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan shadow: shadow map) dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada shadow: shadow map), kekeliruan khas pembaca adalah tertukar antara shadow: shadow map) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian contoh penerapan gagasan shadow: shadow map). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai shadow: shadow map) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan shadow: shadow map)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: shadow: shadow map) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada shadow: shadow map) bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal shadow: shadow map) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan shadow: shadow map) diambil kasus yang memuat shadow: shadow map), lalu shadow: shadow map) dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data shadow: shadow map) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga shadow: shadow map) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar shadow: shadow map)") dan subbab berikutnya ("Pertanyaan terbuka terkait shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan shadow: shadow map) dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian contoh penerapan gagasan shadow: shadow map). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil shadow: shadow map) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait shadow: shadow map) dalam contoh penerapan gagasan shadow: shadow map)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian contoh penerapan gagasan shadow: shadow map). Pada akhir subbab, pembaca sanggup membedakan shadow: shadow map) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan shadow: shadow map).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang shadow: shadow map) dalam contoh penerapan gagasan shadow: shadow map)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah shadow: shadow map), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks shadow: shadow map).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada shadow: shadow map), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan shadow: shadow map) yang memuat shadow: shadow map): diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada shadow: shadow map) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada shadow: shadow map) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada shadow: shadow map), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan shadow: shadow map). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait shadow: shadow map)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian contoh penerapan gagasan shadow: shadow map). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok shadow: shadow map) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan shadow: shadow map) dalam contoh penerapan gagasan shadow: shadow map)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: shadow: shadow map) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — shadow: shadow map) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan shadow: shadow map), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada shadow: shadow map) bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal shadow: shadow map) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan shadow: shadow map) diambil kasus yang memuat shadow: shadow map), lalu shadow: shadow map) dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data shadow: shadow map) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga shadow: shadow map) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang shadow: shadow map)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan shadow: shadow map) dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada shadow: shadow map), kekeliruan khas pembaca adalah tertukar antara shadow: shadow map) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian contoh penerapan gagasan shadow: shadow map). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok shadow: shadow map) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam shadow: shadow map) dalam contoh penerapan gagasan shadow: shadow map)</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: RT Cores Turing 2018 mempercepat ray tracing. Pembaca dikenalkan pada kosakata pokoknya — shadow: shadow map) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan shadow: shadow map), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan shadow: shadow map). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan shadow: shadow map) untuk dipakai pada bab berikutnya, "Mekanisme di balik global illumination sekilas". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mekanisme di balik global illumination sekilas</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui bukti, data, dan contoh pendukung global illumination sekilas; Penerapan global illumination sekilas pada kasus nyata; Salah tafsir yang lazim mengenai global illumination sekilas; Pertanyaan terbuka terkait global illumination sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik global illumination sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian mekanisme di balik global illumination sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai global illumination sekilas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik global illumination sekilas</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung global illumination sekilas pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti global illumination sekilas sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (global illumination sekilas) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik global illumination sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur global illumination sekilas diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi global illumination sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus global illumination sekilas dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada global illumination sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data global illumination sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang global illumination sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan global illumination sekilas pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, global illumination sekilas meletakkan bekal bagi seluruh rangkaian mekanisme di balik global illumination sekilas. Ke depan, hasilnya diteruskan ke "Penerapan global illumination sekilas pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil global illumination sekilas sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan global illumination sekilas pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian mekanisme di balik global illumination sekilas. Pada akhir subbab, pembaca sanggup membedakan global illumination sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik global illumination sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan global illumination sekilas pada kasus nyata dalam mekanisme di balik global illumination sekilas</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: global illumination sekilas dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — global illumination sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik global illumination sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada global illumination sekilas bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal global illumination sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik global illumination sekilas diambil kasus yang memuat global illumination sekilas, lalu global illumination sekilas dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data global illumination sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga global illumination sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik global illumination sekilas. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung global illumination sekilas") dan subbab berikutnya ("Salah tafsir yang lazim mengenai global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung global illumination sekilas" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai global illumination sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan mekanisme di balik global illumination sekilas dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada global illumination sekilas, kekeliruan khas pembaca adalah tertukar antara global illumination sekilas dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian mekanisme di balik global illumination sekilas. Pada akhir subbab, pembaca sanggup membedakan global illumination sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik global illumination sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai global illumination sekilas dalam mekanisme di balik global illumination sekilas</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah global illumination sekilas, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (global illumination sekilas) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik global illumination sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks global illumination sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada global illumination sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik global illumination sekilas yang memuat global illumination sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada global illumination sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada global illumination sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada global illumination sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan global illumination sekilas pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan global illumination sekilas pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait global illumination sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada global illumination sekilas ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pipeline hibrida meraster visibilitas utama, meray efek pilihan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian mekanisme di balik global illumination sekilas. Pada akhir subbab, pembaca sanggup membedakan global illumination sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik global illumination sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait global illumination sekilas dalam mekanisme di balik global illumination sekilas</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: global illumination sekilas dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — global illumination sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik global illumination sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada global illumination sekilas bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal global illumination sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik global illumination sekilas diambil kasus yang memuat global illumination sekilas, lalu global illumination sekilas dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data global illumination sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga global illumination sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik global illumination sekilas. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai global illumination sekilas") dan subbab berikutnya ("Sejarah singkat pemahaman tentang global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai global illumination sekilas" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang global illumination sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan mekanisme di balik global illumination sekilas dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian mekanisme di balik global illumination sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok global illumination sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang global illumination sekilas dalam mekanisme di balik global illumination sekilas</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti global illumination sekilas sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — global illumination sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik global illumination sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur global illumination sekilas diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi global illumination sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus global illumination sekilas dari awal sampai akhir: rumusan soal, penerapan pakem Phong menaungi per piksel; Gouraud per verteks pada global illumination sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data global illumination sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang global illumination sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik global illumination sekilas. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait global illumination sekilas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait global illumination sekilas" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan global illumination sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil global illumination sekilas sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian mekanisme di balik global illumination sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok global illumination sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan global illumination sekilas dalam mekanisme di balik global illumination sekilas</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti global illumination sekilas sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (global illumination sekilas) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik global illumination sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur global illumination sekilas diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi global illumination sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus global illumination sekilas dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada global illumination sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data global illumination sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang global illumination sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik global illumination sekilas. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang global illumination sekilas" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik global illumination sekilas untuk dipakai pada bab berikutnya, "Model teoretis untuk global illumination sekilas". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil global illumination sekilas sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada global illumination sekilas rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik global illumination sekilas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Phong menaungi per piksel; Gouraud per verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Model teoretis untuk global illumination sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian global illumination sekilas dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar global illumination sekilas; Mekanisme global illumination sekilas langkah demi langkah; Batas keabsahan dan kegagalan model global illumination sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk global illumination sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian global illumination sekilas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian model teoretis untuk global illumination sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil global illumination sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian global illumination sekilas dalam model teoretis untuk global illumination sekilas</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah global illumination sekilas, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (global illumination sekilas) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk global illumination sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks global illumination sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada global illumination sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk global illumination sekilas yang memuat global illumination sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada global illumination sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada global illumination sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada global illumination sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk global illumination sekilas. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, global illumination sekilas meletakkan bekal bagi seluruh rangkaian model teoretis untuk global illumination sekilas. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar global illumination sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian model teoretis untuk global illumination sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil global illumination sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk global illumination sekilas</li>
    <li>Pokok hubungan dasar global illumination sekilas pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti global illumination sekilas sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — global illumination sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk global illumination sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur global illumination sekilas diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi global illumination sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus global illumination sekilas dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada global illumination sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data global illumination sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang global illumination sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian global illumination sekilas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme global illumination sekilas langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian global illumination sekilas dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme global illumination sekilas langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil global illumination sekilas sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada global illumination sekilas rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk global illumination sekilas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Phong menaungi per piksel; Gouraud per verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme global illumination sekilas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian model teoretis untuk global illumination sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil global illumination sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme global illumination sekilas langkah demi langkah dalam model teoretis untuk global illumination sekilas</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah global illumination sekilas, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — global illumination sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk global illumination sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks global illumination sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada global illumination sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk global illumination sekilas yang memuat global illumination sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada global illumination sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada global illumination sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada global illumination sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk global illumination sekilas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar global illumination sekilas") dan subbab berikutnya ("Batas keabsahan dan kegagalan model global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar global illumination sekilas" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model global illumination sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada global illumination sekilas ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Phong menaungi per piksel; Gouraud per verteks); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian model teoretis untuk global illumination sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok global illumination sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk global illumination sekilas</li>
    <li>Pokok kegagalan model global illumination sekilas pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah global illumination sekilas, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (global illumination sekilas) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk global illumination sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks global illumination sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada global illumination sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk global illumination sekilas yang memuat global illumination sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada global illumination sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada global illumination sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada global illumination sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme global illumination sekilas langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme global illumination sekilas langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait global illumination sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian model teoretis untuk global illumination sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok global illumination sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait global illumination sekilas dalam model teoretis untuk global illumination sekilas</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah global illumination sekilas, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — global illumination sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk global illumination sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks global illumination sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada global illumination sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk global illumination sekilas yang memuat global illumination sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem Phong menaungi per piksel; Gouraud per verteks diterapkan pada global illumination sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada global illumination sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada global illumination sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model global illumination sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model global illumination sekilas" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam global illumination sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian model teoretis untuk global illumination sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok global illumination sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam global illumination sekilas dalam model teoretis untuk global illumination sekilas</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah global illumination sekilas, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (global illumination sekilas) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk global illumination sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks global illumination sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada global illumination sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk global illumination sekilas yang memuat global illumination sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada global illumination sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada global illumination sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada global illumination sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait global illumination sekilas" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk global illumination sekilas untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang PBR: albedo, roughness, metallic". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme PBR: albedo, roughness, metallic langkah demi langkah; Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic; Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic; Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang PBR: albedo, roughness, metallic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme PBR: albedo, roughness, metallic langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PBR: albedo tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PBR: albedo dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PBR: albedo, roughness, metallic dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — PBR: albedo; roughness; metallic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PBR: albedo, roughness, metallic bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PBR: albedo, roughness, metallic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang PBR: albedo, roughness, metallic diambil kasus yang memuat PBR: albedo, lalu PBR: albedo, roughness, metallic dikerjakan mengikuti pakem Lumen Unreal Engine 5 mendekati iluminasi global sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PBR: albedo dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PBR: albedo, roughness, metallic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PBR: albedo, roughness, metallic meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang PBR: albedo, roughness, metallic dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PBR: albedo, roughness, metallic, kekeliruan khas pembaca adalah tertukar antara PBR: albedo dan roughness, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PBR: albedo tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PBR: albedo pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PBR: albedo, roughness, metallic dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — PBR: albedo; roughness; metallic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PBR: albedo, roughness, metallic bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PBR: albedo, roughness, metallic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang PBR: albedo, roughness, metallic diambil kasus yang memuat PBR: albedo, lalu PBR: albedo, roughness, metallic dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PBR: albedo dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PBR: albedo, roughness, metallic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme PBR: albedo, roughness, metallic langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PBR: albedo, roughness, metallic langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang PBR: albedo, roughness, metallic dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PBR: albedo dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok kegagalan model PBR: albedo pada subbab ini</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PBR: albedo, roughness, metallic dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Unsur istilah yang menyusunnya (PBR: albedo; roughness; metallic) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang PBR: albedo, roughness, metallic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PBR: albedo, roughness, metallic bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PBR: albedo, roughness, metallic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang PBR: albedo, roughness, metallic diambil kasus yang memuat PBR: albedo, lalu PBR: albedo, roughness, metallic dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PBR: albedo dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PBR: albedo, roughness, metallic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang PBR: albedo, roughness, metallic dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PBR: albedo — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PBR: albedo dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PBR: albedo, roughness, metallic, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (PBR: albedo; roughness; metallic) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang PBR: albedo, roughness, metallic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PBR: albedo, roughness, metallic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PBR: albedo, roughness, metallic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang PBR: albedo, roughness, metallic yang memuat PBR: albedo: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada PBR: albedo, roughness, metallic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PBR: albedo diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PBR: albedo, roughness, metallic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PBR: albedo, roughness, metallic ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RT Cores Turing 2018 mempercepat ray tracing); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PBR: albedo tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PBR: albedo dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PBR: albedo, roughness, metallic sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — PBR: albedo; roughness; metallic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PBR: albedo, roughness, metallic diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PBR: albedo, roughness, metallic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PBR: albedo dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada PBR: albedo, roughness, metallic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PBR: albedo yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PBR: albedo, roughness, metallic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic") dan subbab berikutnya ("Sintesis sementara mengenai PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Phong menaungi per piksel; Gouraud per verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PBR: albedo, roughness, metallic sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PBR: albedo, roughness, metallic rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian salah tafsir yang lazim tentang PBR: albedo, roughness, metallic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PBR: albedo — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PBR: albedo dalam salah tafsir yang lazim tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PBR: albedo, roughness, metallic, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — PBR: albedo; roughness; metallic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang PBR: albedo, roughness, metallic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PBR: albedo, roughness, metallic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PBR: albedo, roughness, metallic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang PBR: albedo, roughness, metallic yang memuat PBR: albedo: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada PBR: albedo, roughness, metallic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PBR: albedo diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PBR: albedo, roughness, metallic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang PBR: albedo, roughness, metallic untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini; Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur); Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur); Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (game dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; arsitektur) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem Phong menaungi per piksel; Gouraud per verteks pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, arsitektur) meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Lumen Unreal Engine 5 mendekati iluminasi global; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (game dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Unsur istilah yang menyusunnya (aplikasi (game; film; arsitektur)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, film, arsitektur) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; arsitektur) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Lumen Unreal Engine 5 mendekati iluminasi global; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (aplikasi (game; film; arsitektur)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, film, arsitektur) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Phong menaungi per piksel; Gouraud per verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (game dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, arsitektur), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, arsitektur).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, arsitektur), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada aplikasi (game, film, arsitektur) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, arsitektur), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi (game, film, arsitektur) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi (game, film, arsitektur)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pertanyaan terbuka seputar aplikasi (game, film, arsitektur)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur); Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur); Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi (game, film, arsitektur) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (game dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, arsitektur) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Unsur istilah yang menyusunnya (aplikasi (game; film; arsitektur)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (game, film, arsitektur) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, arsitektur) bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, arsitektur) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi (game, film, arsitektur) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, arsitektur) dikerjakan mengikuti pakem Lumen Unreal Engine 5 mendekati iluminasi global sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, arsitektur) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, arsitektur) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi (game, film, arsitektur) dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, arsitektur), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; arsitektur) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi (game, film, arsitektur), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, arsitektur).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, arsitektur), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (game, film, arsitektur) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada aplikasi (game, film, arsitektur) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, arsitektur), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (game, film, arsitektur) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur)</li>
    <li>Pokok kegagalan model aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, arsitektur) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, arsitektur) bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, arsitektur) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi (game, film, arsitektur) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, arsitektur) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, arsitektur) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi (game, film, arsitektur) dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (aplikasi (game; film; arsitektur)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (game, film, arsitektur) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (game dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem Phong menaungi per piksel; Gouraud per verteks pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi (game, film, arsitektur) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang shadow: shadow map)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Lumen Unreal Engine 5 mendekati iluminasi global; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Batas keabsahan uraian tentang shadow: shadow map)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian shadow: shadow map) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar shadow: shadow map); Mekanisme shadow: shadow map) langkah demi langkah; Bukti, data, dan contoh pendukung shadow: shadow map). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang shadow: shadow map) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian shadow: shadow map) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian batas keabsahan uraian tentang shadow: shadow map). Pada akhir subbab, pembaca sanggup membedakan shadow: shadow map) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang shadow: shadow map).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian shadow: shadow map) dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah shadow: shadow map), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks shadow: shadow map).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada shadow: shadow map), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang shadow: shadow map) yang memuat shadow: shadow map): diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada shadow: shadow map) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada shadow: shadow map) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada shadow: shadow map), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang shadow: shadow map). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, shadow: shadow map) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang shadow: shadow map). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian batas keabsahan uraian tentang shadow: shadow map). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok shadow: shadow map) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Pokok hubungan dasar shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: shadow: shadow map) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — shadow: shadow map) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang shadow: shadow map), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada shadow: shadow map) bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal shadow: shadow map) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang shadow: shadow map) diambil kasus yang memuat shadow: shadow map), lalu shadow: shadow map) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data shadow: shadow map) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga shadow: shadow map) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang shadow: shadow map). Ruang subbab sebelumnya ("Pengertian shadow: shadow map) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme shadow: shadow map) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian shadow: shadow map) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme shadow: shadow map) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang shadow: shadow map) dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada shadow: shadow map), kekeliruan khas pembaca adalah tertukar antara shadow: shadow map) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme shadow: shadow map) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian batas keabsahan uraian tentang shadow: shadow map). Pada akhir subbab, pembaca sanggup membedakan shadow: shadow map) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang shadow: shadow map).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme shadow: shadow map) langkah demi langkah dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah shadow: shadow map), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (shadow: shadow map)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang shadow: shadow map) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks shadow: shadow map).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada shadow: shadow map), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang shadow: shadow map) yang memuat shadow: shadow map): diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada shadow: shadow map) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada shadow: shadow map) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada shadow: shadow map), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang shadow: shadow map). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar shadow: shadow map)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada shadow: shadow map) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anggaran 16,7 milidetik per bingkai untuk 60 fps); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian batas keabsahan uraian tentang shadow: shadow map). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok shadow: shadow map) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme shadow: shadow map) langkah demi langkah") dan subbab berikutnya ("Penerapan shadow: shadow map) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme shadow: shadow map) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan shadow: shadow map) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Phong menaungi per piksel; Gouraud per verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan shadow: shadow map) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian batas keabsahan uraian tentang shadow: shadow map). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai shadow: shadow map) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan shadow: shadow map) pada kasus nyata dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Pembaca dikenalkan pada kosakata pokoknya — shadow: shadow map) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang shadow: shadow map), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang shadow: shadow map). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Lumen Unreal Engine 5 mendekati iluminasi global; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada shadow: shadow map) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang shadow: shadow map). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian batas keabsahan uraian tentang shadow: shadow map). Pada akhir subbab, pembaca sanggup membedakan shadow: shadow map) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang shadow: shadow map).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang shadow: shadow map) dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: RT Cores Turing 2018 mempercepat ray tracing. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan shadow: shadow map) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan shadow: shadow map) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian batas keabsahan uraian tentang shadow: shadow map). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil shadow: shadow map) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam shadow: shadow map) dalam batas keabsahan uraian tentang shadow: shadow map)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah shadow: shadow map), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks shadow: shadow map).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada shadow: shadow map), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang shadow: shadow map) yang memuat shadow: shadow map): diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada shadow: shadow map) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada shadow: shadow map) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada shadow: shadow map), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang shadow: shadow map). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang shadow: shadow map) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada shadow: shadow map)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Phong menaungi per piksel; Gouraud per verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Parameter penentu dan sensitivitasnya pada shadow: shadow map)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian shadow: shadow map) dan kedudukannya dalam bab ini; Mekanisme shadow: shadow map) langkah demi langkah; Batas keabsahan dan kegagalan model shadow: shadow map); Teknik pengukuran yang terkait dengan shadow: shadow map). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada shadow: shadow map) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian shadow: shadow map) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada shadow: shadow map). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai shadow: shadow map) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian shadow: shadow map) dalam parameter penentu dan sensitivitasnya pada shadow: shadow map)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah shadow: shadow map), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks shadow: shadow map).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada shadow: shadow map), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada shadow: shadow map) yang memuat shadow: shadow map): diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada shadow: shadow map) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada shadow: shadow map) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada shadow: shadow map), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada shadow: shadow map). Ruang subbab berikutnya ("Mekanisme shadow: shadow map) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, shadow: shadow map) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada shadow: shadow map). Ke depan, hasilnya diteruskan ke "Mekanisme shadow: shadow map) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme shadow: shadow map) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada shadow: shadow map). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil shadow: shadow map) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme shadow: shadow map) langkah demi langkah dalam parameter penentu dan sensitivitasnya pada shadow: shadow map)</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: shadow: shadow map) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (shadow: shadow map)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada shadow: shadow map) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada shadow: shadow map) bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal shadow: shadow map) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada shadow: shadow map) diambil kasus yang memuat shadow: shadow map), lalu shadow: shadow map) dikerjakan mengikuti pakem Lumen Unreal Engine 5 mendekati iluminasi global sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data shadow: shadow map) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga shadow: shadow map) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian shadow: shadow map) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian shadow: shadow map) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada shadow: shadow map) dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada shadow: shadow map), kekeliruan khas pembaca adalah tertukar antara shadow: shadow map) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada shadow: shadow map). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil shadow: shadow map) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada shadow: shadow map)</li>
    <li>Pokok kegagalan model shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — shadow: shadow map) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada shadow: shadow map), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme shadow: shadow map) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme shadow: shadow map) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada shadow: shadow map). Pada akhir subbab, pembaca sanggup membedakan shadow: shadow map) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada shadow: shadow map).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan shadow: shadow map) dalam parameter penentu dan sensitivitasnya pada shadow: shadow map)</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (shadow: shadow map)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada shadow: shadow map) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model shadow: shadow map)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada shadow: shadow map) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada shadow: shadow map). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada shadow: shadow map). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai shadow: shadow map) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam shadow: shadow map) dalam parameter penentu dan sensitivitasnya pada shadow: shadow map)</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: shadow: shadow map) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — shadow: shadow map) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada shadow: shadow map), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada shadow: shadow map) bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal shadow: shadow map) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada shadow: shadow map) diambil kasus yang memuat shadow: shadow map), lalu shadow: shadow map) dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data shadow: shadow map) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga shadow: shadow map) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada shadow: shadow map). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada shadow: shadow map) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan global illumination sekilas". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada shadow: shadow map) dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh penerapan gagasan global illumination sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian global illumination sekilas dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar global illumination sekilas; Mekanisme global illumination sekilas langkah demi langkah; Penerapan global illumination sekilas pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan global illumination sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian global illumination sekilas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian contoh penerapan gagasan global illumination sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai global illumination sekilas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian global illumination sekilas dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: global illumination sekilas dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (global illumination sekilas) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan global illumination sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada global illumination sekilas bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal global illumination sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan global illumination sekilas diambil kasus yang memuat global illumination sekilas, lalu global illumination sekilas dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data global illumination sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga global illumination sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan global illumination sekilas. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, global illumination sekilas meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan global illumination sekilas. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar global illumination sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan global illumination sekilas dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian contoh penerapan gagasan global illumination sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok global illumination sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Pokok hubungan dasar global illumination sekilas pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: global illumination sekilas dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (global illumination sekilas) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan global illumination sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada global illumination sekilas bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal global illumination sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan global illumination sekilas diambil kasus yang memuat global illumination sekilas, lalu global illumination sekilas dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data global illumination sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga global illumination sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian global illumination sekilas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme global illumination sekilas langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian global illumination sekilas dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme global illumination sekilas langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan global illumination sekilas dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada global illumination sekilas, kekeliruan khas pembaca adalah tertukar antara global illumination sekilas dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme global illumination sekilas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian contoh penerapan gagasan global illumination sekilas. Pada akhir subbab, pembaca sanggup membedakan global illumination sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan global illumination sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme global illumination sekilas langkah demi langkah dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti global illumination sekilas sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — global illumination sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan global illumination sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur global illumination sekilas diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi global illumination sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus global illumination sekilas dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada global illumination sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data global illumination sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang global illumination sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan global illumination sekilas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar global illumination sekilas") dan subbab berikutnya ("Penerapan global illumination sekilas pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar global illumination sekilas" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan global illumination sekilas pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil global illumination sekilas sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada global illumination sekilas rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan global illumination sekilas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RT Cores Turing 2018 mempercepat ray tracing, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan global illumination sekilas pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian contoh penerapan gagasan global illumination sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai global illumination sekilas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan global illumination sekilas pada kasus nyata dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah global illumination sekilas, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (global illumination sekilas) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan global illumination sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks global illumination sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada global illumination sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan global illumination sekilas yang memuat global illumination sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada global illumination sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada global illumination sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada global illumination sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme global illumination sekilas langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme global illumination sekilas langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai global illumination sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada global illumination sekilas ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RT Cores Turing 2018 mempercepat ray tracing); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian contoh penerapan gagasan global illumination sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok global illumination sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai global illumination sekilas dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah global illumination sekilas, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (global illumination sekilas) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan global illumination sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks global illumination sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada global illumination sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan global illumination sekilas yang memuat global illumination sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada global illumination sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada global illumination sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada global illumination sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan global illumination sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan global illumination sekilas pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan global illumination sekilas pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang global illumination sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Phong menaungi per piksel; Gouraud per verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada global illumination sekilas ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian contoh penerapan gagasan global illumination sekilas. Pada akhir subbab, pembaca sanggup membedakan global illumination sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan global illumination sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang global illumination sekilas dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: global illumination sekilas dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — global illumination sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan global illumination sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada global illumination sekilas bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal global illumination sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan global illumination sekilas diambil kasus yang memuat global illumination sekilas, lalu global illumination sekilas dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data global illumination sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga global illumination sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan global illumination sekilas. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai global illumination sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai global illumination sekilas" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam global illumination sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan global illumination sekilas dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam global illumination sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan global illumination sekilas secara tepat dalam rangkaian contoh penerapan gagasan global illumination sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil global illumination sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam global illumination sekilas dalam contoh penerapan gagasan global illumination sekilas</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti global illumination sekilas sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — global illumination sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan global illumination sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur global illumination sekilas diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi global illumination sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus global illumination sekilas dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada global illumination sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data global illumination sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang global illumination sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan global illumination sekilas. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang global illumination sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang global illumination sekilas" sebagai bekal masuk; tanpa bekal itu, global illumination sekilas kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan global illumination sekilas untuk dipakai pada bab berikutnya, "Studi kasus: PBR: albedo, roughness, metallic pada sistem nyata". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Phong menaungi per piksel; Gouraud per verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil global illumination sekilas sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme PBR: albedo, roughness, metallic langkah demi langkah; Penerapan PBR: albedo, roughness, metallic pada kasus nyata; Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic; Pertanyaan terbuka terkait PBR: albedo, roughness, metallic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: PBR: albedo, roughness, metallic pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme PBR: albedo, roughness, metallic langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PBR: albedo — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PBR: albedo dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic langkah demi langkah pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PBR: albedo, roughness, metallic dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (PBR: albedo; roughness; metallic) diurai lebih dulu, sebab kekeliruan pada studi kasus: PBR: albedo, roughness, metallic pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PBR: albedo, roughness, metallic bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PBR: albedo, roughness, metallic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: PBR: albedo, roughness, metallic pada sistem nyata diambil kasus yang memuat PBR: albedo, lalu PBR: albedo, roughness, metallic dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PBR: albedo dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PBR: albedo, roughness, metallic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Ruang subbab berikutnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PBR: albedo, roughness, metallic meletakkan bekal bagi seluruh rangkaian studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan PBR: albedo, roughness, metallic pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: PBR: albedo, roughness, metallic pada sistem nyata dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PBR: albedo, roughness, metallic, kekeliruan khas pembaca adalah tertukar antara PBR: albedo dan roughness, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan PBR: albedo, roughness, metallic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PBR: albedo dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PBR: albedo dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PBR: albedo, roughness, metallic sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Unsur istilah yang menyusunnya (PBR: albedo; roughness; metallic) diurai lebih dulu, sebab kekeliruan pada studi kasus: PBR: albedo, roughness, metallic pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PBR: albedo, roughness, metallic diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PBR: albedo, roughness, metallic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PBR: albedo dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada PBR: albedo, roughness, metallic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PBR: albedo yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PBR: albedo, roughness, metallic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme PBR: albedo, roughness, metallic langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PBR: albedo, roughness, metallic langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PBR: albedo, roughness, metallic sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PBR: albedo, roughness, metallic rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan PBR: albedo dari roughness dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok kegagalan model PBR: albedo pada subbab ini</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PBR: albedo, roughness, metallic, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Pembaca dikenalkan pada kosakata pokoknya — PBR: albedo; roughness; metallic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: PBR: albedo, roughness, metallic pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PBR: albedo, roughness, metallic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PBR: albedo, roughness, metallic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: PBR: albedo, roughness, metallic pada sistem nyata yang memuat PBR: albedo: diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada PBR: albedo, roughness, metallic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PBR: albedo diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PBR: albedo, roughness, metallic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PBR: albedo, roughness, metallic pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PBR: albedo, roughness, metallic pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PBR: albedo tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PBR: albedo dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PBR: albedo, roughness, metallic dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — PBR: albedo; roughness; metallic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PBR: albedo, roughness, metallic bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PBR: albedo, roughness, metallic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: PBR: albedo, roughness, metallic pada sistem nyata diambil kasus yang memuat PBR: albedo, lalu PBR: albedo, roughness, metallic dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PBR: albedo dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PBR: albedo, roughness, metallic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: PBR: albedo, roughness, metallic pada sistem nyata dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PBR: albedo tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PBR: albedo dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PBR: albedo, roughness, metallic sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — PBR: albedo; roughness; metallic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PBR: albedo, roughness, metallic diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PBR: albedo, roughness, metallic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PBR: albedo dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada PBR: albedo, roughness, metallic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PBR: albedo yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PBR: albedo, roughness, metallic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PBR: albedo, roughness, metallic") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PBR: albedo, roughness, metallic sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PBR: albedo — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PBR: albedo dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PBR: albedo, roughness, metallic sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — PBR: albedo; roughness; metallic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PBR: albedo, roughness, metallic diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PBR: albedo, roughness, metallic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PBR: albedo dari awal sampai akhir: rumusan soal, penerapan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan pada PBR: albedo, roughness, metallic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PBR: albedo yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PBR: albedo, roughness, metallic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PBR: albedo, roughness, metallic pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PBR: albedo, roughness, metallic sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PBR: albedo, roughness, metallic rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PBR: albedo dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PBR: albedo dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PBR: albedo, roughness, metallic, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — PBR: albedo; roughness; metallic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PBR: albedo, roughness, metallic pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PBR: albedo, roughness, metallic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PBR: albedo, roughness, metallic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: PBR: albedo, roughness, metallic pada sistem nyata yang memuat PBR: albedo: diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada PBR: albedo, roughness, metallic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PBR: albedo diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PBR: albedo, roughness, metallic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PBR: albedo, roughness, metallic pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: PBR: albedo, roughness, metallic pada sistem nyata untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang shadow: shadow map)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Sejarah perkembangan pemahaman tentang shadow: shadow map)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar shadow: shadow map); Mekanisme shadow: shadow map) langkah demi langkah; Bukti, data, dan contoh pendukung shadow: shadow map); Salah tafsir yang lazim mengenai shadow: shadow map). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang shadow: shadow map) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang shadow: shadow map). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai shadow: shadow map) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang shadow: shadow map)</li>
    <li>Pokok hubungan dasar shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme shadow: shadow map) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, shadow: shadow map) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang shadow: shadow map). Ke depan, hasilnya diteruskan ke "Mekanisme shadow: shadow map) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada shadow: shadow map) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang shadow: shadow map). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme shadow: shadow map) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang shadow: shadow map). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai shadow: shadow map) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme shadow: shadow map) langkah demi langkah dalam sejarah perkembangan pemahaman tentang shadow: shadow map)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: shadow: shadow map) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada shadow: shadow map) bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal shadow: shadow map) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang shadow: shadow map) diambil kasus yang memuat shadow: shadow map), lalu shadow: shadow map) dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data shadow: shadow map) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga shadow: shadow map) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar shadow: shadow map)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang shadow: shadow map) dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada shadow: shadow map), kekeliruan khas pembaca adalah tertukar antara shadow: shadow map) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang shadow: shadow map). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok shadow: shadow map) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang shadow: shadow map)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme shadow: shadow map) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme shadow: shadow map) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang shadow: shadow map). Pada akhir subbab, pembaca sanggup membedakan shadow: shadow map) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang shadow: shadow map).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai shadow: shadow map) dalam sejarah perkembangan pemahaman tentang shadow: shadow map)</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah shadow: shadow map), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: RT Cores Turing 2018 mempercepat ray tracing. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks shadow: shadow map).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada shadow: shadow map), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang shadow: shadow map) yang memuat shadow: shadow map): diketahui dan ditanyakan ditulis lebih dulu, pakem Phong menaungi per piksel; Gouraud per verteks diterapkan pada shadow: shadow map) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada shadow: shadow map) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada shadow: shadow map), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang shadow: shadow map). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada shadow: shadow map) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang shadow: shadow map). Pada akhir subbab, pembaca sanggup membedakan shadow: shadow map) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang shadow: shadow map).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam shadow: shadow map) dalam sejarah perkembangan pemahaman tentang shadow: shadow map)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: shadow: shadow map) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — shadow: shadow map) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang shadow: shadow map), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada shadow: shadow map) bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal shadow: shadow map) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang shadow: shadow map) diambil kasus yang memuat shadow: shadow map), lalu shadow: shadow map) dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data shadow: shadow map) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga shadow: shadow map) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai shadow: shadow map)") dan subbab berikutnya ("Sintesis sementara mengenai shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang shadow: shadow map) dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang shadow: shadow map). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai shadow: shadow map) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai shadow: shadow map) dalam sejarah perkembangan pemahaman tentang shadow: shadow map)</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah shadow: shadow map), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks shadow: shadow map).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada shadow: shadow map), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang shadow: shadow map) yang memuat shadow: shadow map): diketahui dan ditanyakan ditulis lebih dulu, pakem Phong menaungi per piksel; Gouraud per verteks diterapkan pada shadow: shadow map) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada shadow: shadow map) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada shadow: shadow map), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang shadow: shadow map). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang shadow: shadow map) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian lighting (Phong, Blinn-Phong dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong; Batas keabsahan dan kegagalan model lighting (Phong, Blinn-Phong; Pertanyaan terbuka terkait lighting (Phong, Blinn-Phong. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian lighting (Phong, Blinn-Phong dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lighting (Phong tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian lighting (Phong dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lighting (Phong, Blinn-Phong dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (lighting (Phong; blinn-Phong) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lighting (Phong, Blinn-Phong bertumpu pada pakem kelompok ini: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lighting (Phong, Blinn-Phong dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong diambil kasus yang memuat lighting (Phong, lalu lighting (Phong, Blinn-Phong dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lighting (Phong dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lighting (Phong, Blinn-Phong harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, lighting (Phong, Blinn-Phong meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong dengan pakem RT Cores Turing 2018 mempercepat ray tracing; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil lighting (Phong dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung lighting (Phong pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lighting (Phong, Blinn-Phong, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — lighting (Phong; blinn-Phong — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lighting (Phong, Blinn-Phong.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lighting (Phong, Blinn-Phong, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong yang memuat lighting (Phong: diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada lighting (Phong, Blinn-Phong baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lighting (Phong diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lighting (Phong, Blinn-Phong, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Ruang subbab sebelumnya ("Pengertian lighting (Phong, Blinn-Phong dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian lighting (Phong, Blinn-Phong dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, lighting (Phong, Blinn-Phong kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model lighting (Phong, Blinn-Phong", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lighting (Phong tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</li>
    <li>Pokok kegagalan model lighting (Phong pada subbab ini</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lighting (Phong, Blinn-Phong sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (lighting (Phong; blinn-Phong) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lighting (Phong, Blinn-Phong diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lighting (Phong, Blinn-Phong pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lighting (Phong dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada lighting (Phong, Blinn-Phong, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lighting (Phong yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lighting (Phong, Blinn-Phong dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong") dan subbab berikutnya ("Pertanyaan terbuka terkait lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong" sebagai bekal masuk; tanpa bekal itu, lighting (Phong, Blinn-Phong kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait lighting (Phong, Blinn-Phong", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lighting (Phong, Blinn-Phong sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lighting (Phong — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait lighting (Phong dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lighting (Phong, Blinn-Phong, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — lighting (Phong; blinn-Phong — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lighting (Phong, Blinn-Phong.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lighting (Phong, Blinn-Phong, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong yang memuat lighting (Phong: diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada lighting (Phong, Blinn-Phong baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lighting (Phong diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lighting (Phong, Blinn-Phong, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model lighting (Phong, Blinn-Phong") dan subbab berikutnya ("Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model lighting (Phong, Blinn-Phong" sebagai bekal masuk; tanpa bekal itu, lighting (Phong, Blinn-Phong kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lighting (Phong tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang lighting (Phong dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lighting (Phong, Blinn-Phong, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — lighting (Phong; blinn-Phong — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lighting (Phong, Blinn-Phong.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lighting (Phong, Blinn-Phong, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong yang memuat lighting (Phong: diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada lighting (Phong, Blinn-Phong baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lighting (Phong diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lighting (Phong, Blinn-Phong, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait lighting (Phong, Blinn-Phong") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait lighting (Phong, Blinn-Phong" sebagai bekal masuk; tanpa bekal itu, lighting (Phong, Blinn-Phong kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lighting (Phong tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan lighting (Phong dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lighting (Phong, Blinn-Phong, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (lighting (Phong; blinn-Phong) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lighting (Phong, Blinn-Phong.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lighting (Phong, Blinn-Phong, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong yang memuat lighting (Phong: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada lighting (Phong, Blinn-Phong baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lighting (Phong diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lighting (Phong, Blinn-Phong, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong" sebagai bekal masuk; tanpa bekal itu, lighting (Phong, Blinn-Phong kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang lighting (Phong, Blinn-Phong untuk dipakai pada bab berikutnya, "Teknik analisis terkait shadow: shadow map)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada lighting (Phong, Blinn-Phong ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RT Cores Turing 2018 mempercepat ray tracing); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Teknik analisis terkait shadow: shadow map)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian shadow: shadow map) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar shadow: shadow map); Salah tafsir yang lazim mengenai shadow: shadow map); Teknik pengukuran yang terkait dengan shadow: shadow map). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait shadow: shadow map) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian shadow: shadow map) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian teknik analisis terkait shadow: shadow map). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil shadow: shadow map) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian shadow: shadow map) dalam teknik analisis terkait shadow: shadow map)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: shadow: shadow map) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada shadow: shadow map) bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal shadow: shadow map) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait shadow: shadow map) diambil kasus yang memuat shadow: shadow map), lalu shadow: shadow map) dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data shadow: shadow map) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga shadow: shadow map) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, shadow: shadow map) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait shadow: shadow map). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait shadow: shadow map) dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian teknik analisis terkait shadow: shadow map). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil shadow: shadow map) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait shadow: shadow map)</li>
    <li>Pokok hubungan dasar shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — shadow: shadow map) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait shadow: shadow map), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian shadow: shadow map) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian shadow: shadow map) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Phong menaungi per piksel; Gouraud per verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada shadow: shadow map) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait shadow: shadow map). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian teknik analisis terkait shadow: shadow map). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok shadow: shadow map) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai shadow: shadow map) dalam teknik analisis terkait shadow: shadow map)</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah shadow: shadow map), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks shadow: shadow map).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada shadow: shadow map), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait shadow: shadow map) yang memuat shadow: shadow map): diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada shadow: shadow map) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada shadow: shadow map) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada shadow: shadow map), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait shadow: shadow map). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar shadow: shadow map)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada shadow: shadow map) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pipeline hibrida meraster visibilitas utama, meray efek pilihan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian teknik analisis terkait shadow: shadow map). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai shadow: shadow map) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan shadow: shadow map) dalam teknik analisis terkait shadow: shadow map)</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: shadow: shadow map) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — RT Cores Turing 2018 mempercepat ray tracing. Pembaca dikenalkan pada kosakata pokoknya — shadow: shadow map) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait shadow: shadow map), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada shadow: shadow map) bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal shadow: shadow map) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait shadow: shadow map) diambil kasus yang memuat shadow: shadow map), lalu shadow: shadow map) dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data shadow: shadow map) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga shadow: shadow map) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait shadow: shadow map). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai shadow: shadow map)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait shadow: shadow map) dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada shadow: shadow map), kekeliruan khas pembaca adalah tertukar antara shadow: shadow map) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian teknik analisis terkait shadow: shadow map). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai shadow: shadow map) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam shadow: shadow map) dalam teknik analisis terkait shadow: shadow map)</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: shadow: shadow map) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada shadow: shadow map) bertumpu pada pakem kelompok ini: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal shadow: shadow map) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait shadow: shadow map) diambil kasus yang memuat shadow: shadow map), lalu shadow: shadow map) dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data shadow: shadow map) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga shadow: shadow map) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait shadow: shadow map) untuk dipakai pada bab berikutnya, "Pendalaman: aplikasi (game, film, arsitektur)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait shadow: shadow map) dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendalaman: aplikasi (game, film, arsitektur)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme aplikasi (game, film, arsitektur) langkah demi langkah; Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur); Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur); Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi (game, film, arsitektur) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian pendalaman: aplikasi (game, film, arsitektur). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (game dalam pendalaman: aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, arsitektur) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, arsitektur) bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, arsitektur) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (game, film, arsitektur) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, arsitektur) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, arsitektur) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (game, film, arsitektur). Ruang subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, arsitektur) meletakkan bekal bagi seluruh rangkaian pendalaman: aplikasi (game, film, arsitektur). Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (game, film, arsitektur) dengan pakem Lumen Unreal Engine 5 mendekati iluminasi global; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (game, film, arsitektur), kekeliruan khas pembaca adalah tertukar antara aplikasi (game dan film, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian pendalaman: aplikasi (game, film, arsitektur). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam pendalaman: aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; arsitektur) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (game, film, arsitektur), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian pendalaman: aplikasi (game, film, arsitektur). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (game dalam pendalaman: aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, arsitektur), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, arsitektur).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, arsitektur), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (game, film, arsitektur) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada aplikasi (game, film, arsitektur) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, arsitektur), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (game, film, arsitektur) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Phong menaungi per piksel; Gouraud per verteks); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian pendalaman: aplikasi (game, film, arsitektur). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam pendalaman: aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, arsitektur), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, arsitektur).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, arsitektur), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (game, film, arsitektur) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada aplikasi (game, film, arsitektur) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, arsitektur), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Phong menaungi per piksel; Gouraud per verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian pendalaman: aplikasi (game, film, arsitektur). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (game dalam pendalaman: aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Unsur istilah yang menyusunnya (aplikasi (game; film; arsitektur)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (game, film, arsitektur) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aplikasi (game, film, arsitektur) untuk dipakai pada bab berikutnya, "Model teoretis untuk shadow: shadow map)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Lumen Unreal Engine 5 mendekati iluminasi global; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Model teoretis untuk shadow: shadow map)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian shadow: shadow map) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung shadow: shadow map); Pertanyaan terbuka terkait shadow: shadow map); Sejarah singkat pemahaman tentang shadow: shadow map). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk shadow: shadow map) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian shadow: shadow map) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian model teoretis untuk shadow: shadow map). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil shadow: shadow map) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian shadow: shadow map) dalam model teoretis untuk shadow: shadow map)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem Phong menaungi per piksel; Gouraud per verteks pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk shadow: shadow map). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, shadow: shadow map) meletakkan bekal bagi seluruh rangkaian model teoretis untuk shadow: shadow map). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian model teoretis untuk shadow: shadow map). Pada akhir subbab, pembaca sanggup membedakan shadow: shadow map) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk shadow: shadow map).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk shadow: shadow map)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung shadow: shadow map) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah shadow: shadow map), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Unsur istilah yang menyusunnya (shadow: shadow map)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk shadow: shadow map) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks shadow: shadow map).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada shadow: shadow map), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk shadow: shadow map) yang memuat shadow: shadow map): diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada shadow: shadow map) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada shadow: shadow map) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada shadow: shadow map), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk shadow: shadow map). Ruang subbab sebelumnya ("Pengertian shadow: shadow map) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian shadow: shadow map) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian model teoretis untuk shadow: shadow map). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai shadow: shadow map) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait shadow: shadow map) dalam model teoretis untuk shadow: shadow map)</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — shadow: shadow map) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk shadow: shadow map). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk shadow: shadow map). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung shadow: shadow map)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian model teoretis untuk shadow: shadow map). Pada akhir subbab, pembaca sanggup membedakan shadow: shadow map) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk shadow: shadow map).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang shadow: shadow map) dalam model teoretis untuk shadow: shadow map)</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah shadow: shadow map), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Pembaca dikenalkan pada kosakata pokoknya — shadow: shadow map) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk shadow: shadow map), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks shadow: shadow map).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada shadow: shadow map), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk shadow: shadow map) yang memuat shadow: shadow map): diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada shadow: shadow map) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada shadow: shadow map) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada shadow: shadow map), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait shadow: shadow map)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan shadow: shadow map)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan shadow: shadow map)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan shadow: shadow map) secara tepat dalam rangkaian model teoretis untuk shadow: shadow map). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil shadow: shadow map) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan shadow: shadow map) dalam model teoretis untuk shadow: shadow map)</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti shadow: shadow map) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: RT Cores Turing 2018 mempercepat ray tracing. Pembaca dikenalkan pada kosakata pokoknya — shadow: shadow map) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk shadow: shadow map), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur shadow: shadow map) diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi shadow: shadow map) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus shadow: shadow map) dari awal sampai akhir: rumusan soal, penerapan pakem Phong menaungi per piksel; Gouraud per verteks pada shadow: shadow map), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data shadow: shadow map) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang shadow: shadow map) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk shadow: shadow map) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang shadow: shadow map)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang shadow: shadow map)" sebagai bekal masuk; tanpa bekal itu, shadow: shadow map) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk shadow: shadow map) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi (game, film, arsitektur)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil shadow: shadow map) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada shadow: shadow map) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk shadow: shadow map). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Batas keabsahan uraian tentang aplikasi (game, film, arsitektur)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur); Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur); Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur); Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi (game, film, arsitektur) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur)</li>
    <li>Pokok hubungan dasar aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, arsitektur), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; arsitektur) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (game, film, arsitektur), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, arsitektur).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, arsitektur), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (game, film, arsitektur) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada aplikasi (game, film, arsitektur) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, arsitektur), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, arsitektur) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (game, film, arsitektur) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RT Cores Turing 2018 mempercepat ray tracing); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; arsitektur) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (game, film, arsitektur), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem Phong menaungi per piksel; Gouraud per verteks pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur)</li>
    <li>Pokok kegagalan model aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Phong menaungi per piksel; Gouraud per verteks; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, arsitektur) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (aplikasi (game; film; arsitektur)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (game, film, arsitektur) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, arsitektur) bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, arsitektur) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi (game, film, arsitektur) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, arsitektur) dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, arsitektur) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi (game, film, arsitektur) dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (game dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, arsitektur), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (aplikasi (game; film; arsitektur)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (game, film, arsitektur) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, arsitektur).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, arsitektur), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (game, film, arsitektur) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada aplikasi (game, film, arsitektur) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, arsitektur), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi (game, film, arsitektur) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur); Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur); Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur); Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, arsitektur) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem Lumen Unreal Engine 5 mendekati iluminasi global; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)</li>
    <li>Pokok kegagalan model aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, arsitektur) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, arsitektur) bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, arsitektur) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, arsitektur) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, arsitektur) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (game dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, arsitektur), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (aplikasi (game; film; arsitektur)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, arsitektur).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, arsitektur), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada aplikasi (game, film, arsitektur) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, arsitektur), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Phong menaungi per piksel; Gouraud per verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (game, film, arsitektur) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (game dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, arsitektur) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, arsitektur) bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, arsitektur) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, arsitektur) dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, arsitektur) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) dengan pakem Phong menaungi per piksel; Gouraud per verteks; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, arsitektur), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, arsitektur).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, arsitektur), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem Phong menaungi per piksel; Gouraud per verteks diterapkan pada aplikasi (game, film, arsitektur) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, arsitektur), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami aplikasi (game, film, arsitektur) untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi (game, film, arsitektur)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Model teoretis untuk aplikasi (game, film, arsitektur)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur); Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur); Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi (game, film, arsitektur) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian model teoretis untuk aplikasi (game, film, arsitektur). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aplikasi (game, film, arsitektur)</li>
    <li>Pokok hubungan dasar aplikasi (game pada subbab ini</li>
    <li>Pokok film pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, arsitektur) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, arsitektur) bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, arsitektur) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi (game, film, arsitektur) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, arsitektur) dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, arsitektur) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi (game, film, arsitektur). Ruang subbab berikutnya ("Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (game, film, arsitektur) meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi (game, film, arsitektur). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi (game, film, arsitektur) dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (game, film, arsitektur), kekeliruan khas pembaca adalah tertukar antara aplikasi (game dan film, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian model teoretis untuk aplikasi (game, film, arsitektur). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (game dalam model teoretis untuk aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi (game, film, arsitektur) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, film, arsitektur) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi (game, film, arsitektur). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Lumen Unreal Engine 5 mendekati iluminasi global, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian model teoretis untuk aplikasi (game, film, arsitektur). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi (game, film, arsitektur).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk aplikasi (game, film, arsitektur)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (game pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (game, film, arsitektur) dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (aplikasi (game; film; arsitektur)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi (game, film, arsitektur) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (game, film, arsitektur) bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (game, film, arsitektur) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi (game, film, arsitektur) diambil kasus yang memuat aplikasi (game, lalu aplikasi (game, film, arsitektur) dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (game, film, arsitektur) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (game, film, arsitektur) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi (game, film, arsitektur) dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian model teoretis untuk aplikasi (game, film, arsitektur). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (game dalam model teoretis untuk aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (game, film, arsitektur) sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (game; film; arsitektur) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi (game, film, arsitektur), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (game, film, arsitektur) diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (game, film, arsitektur) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (game dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada aplikasi (game, film, arsitektur), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (game, film, arsitektur) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (game, film, arsitektur) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (game, film, arsitektur) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi (game, film, arsitektur). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RT Cores Turing 2018 mempercepat ray tracing, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (game, film, arsitektur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (game, film, arsitektur) secara tepat dalam rangkaian model teoretis untuk aplikasi (game, film, arsitektur). Pada akhir subbab, pembaca sanggup membedakan aplikasi (game dari film dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi (game, film, arsitektur).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (game dalam model teoretis untuk aplikasi (game, film, arsitektur)</li>
    <li>Pokok film pada subbab ini</li>
    <li>Pokok arsitektur) pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (game, film, arsitektur), dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — aplikasi (game; film; arsitektur) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi (game, film, arsitektur). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (game, film, arsitektur).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (game, film, arsitektur), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi (game, film, arsitektur) yang memuat aplikasi (game: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada aplikasi (game, film, arsitektur) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (game, film, arsitektur), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi (game, film, arsitektur). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (game, film, arsitektur)" sebagai bekal masuk; tanpa bekal itu, aplikasi (game, film, arsitektur) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi (game, film, arsitektur) untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme PBR: albedo, roughness, metallic langkah demi langkah; Penerapan PBR: albedo, roughness, metallic pada kasus nyata; Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic; Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme PBR: albedo, roughness, metallic langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PBR: albedo tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PBR: albedo dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PBR: albedo, roughness, metallic sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Unsur istilah yang menyusunnya (PBR: albedo; roughness; metallic) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PBR: albedo, roughness, metallic diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PBR: albedo, roughness, metallic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PBR: albedo dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada PBR: albedo, roughness, metallic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PBR: albedo yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PBR: albedo, roughness, metallic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Ruang subbab berikutnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PBR: albedo, roughness, metallic meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Ke depan, hasilnya diteruskan ke "Penerapan PBR: albedo, roughness, metallic pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PBR: albedo, roughness, metallic sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PBR: albedo, roughness, metallic rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Phong menaungi per piksel; Gouraud per verteks, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan PBR: albedo, roughness, metallic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PBR: albedo dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PBR: albedo dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada kasus nyata pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PBR: albedo, roughness, metallic, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — PBR: albedo; roughness; metallic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PBR: albedo, roughness, metallic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PBR: albedo, roughness, metallic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic yang memuat PBR: albedo: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada PBR: albedo, roughness, metallic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PBR: albedo diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PBR: albedo, roughness, metallic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Mekanisme PBR: albedo, roughness, metallic langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PBR: albedo, roughness, metallic langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PBR: albedo, roughness, metallic ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Lumen Unreal Engine 5 mendekati iluminasi global); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PBR: albedo dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PBR: albedo dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PBR: albedo, roughness, metallic sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (PBR: albedo; roughness; metallic) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PBR: albedo, roughness, metallic diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PBR: albedo, roughness, metallic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PBR: albedo dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada PBR: albedo, roughness, metallic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PBR: albedo yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PBR: albedo, roughness, metallic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PBR: albedo, roughness, metallic pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PBR: albedo, roughness, metallic sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PBR: albedo, roughness, metallic rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RT Cores Turing 2018 mempercepat ray tracing, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PBR: albedo dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PBR: albedo dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PBR: albedo, roughness, metallic, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Istilah penyusunnya — PBR: albedo; roughness; metallic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PBR: albedo, roughness, metallic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PBR: albedo, roughness, metallic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic yang memuat PBR: albedo: diketahui dan ditanyakan ditulis lebih dulu, pakem Lumen Unreal Engine 5 mendekati iluminasi global diterapkan pada PBR: albedo, roughness, metallic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PBR: albedo diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PBR: albedo, roughness, metallic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PBR: albedo, roughness, metallic ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RT Cores Turing 2018 mempercepat ray tracing); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PBR: albedo — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PBR: albedo dalam sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PBR: albedo, roughness, metallic dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (PBR: albedo; roughness; metallic) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PBR: albedo, roughness, metallic bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PBR: albedo, roughness, metallic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic diambil kasus yang memuat PBR: albedo, lalu PBR: albedo, roughness, metallic dikerjakan mengikuti pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PBR: albedo dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PBR: albedo, roughness, metallic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic untuk dipakai pada bab berikutnya, "Keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang PBR: albedo, roughness, metallic dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui mekanisme lighting (Phong, Blinn-Phong langkah demi langkah; Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong; Penerapan lighting (Phong, Blinn-Phong pada kasus nyata; Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme lighting (Phong, Blinn-Phong langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lighting (Phong tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme lighting (Phong dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok blinn-Phong langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lighting (Phong, Blinn-Phong dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — lighting (Phong; blinn-Phong — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lighting (Phong, Blinn-Phong bertumpu pada pakem kelompok ini: anggaran 16,7 milidetik per bingkai untuk 60 fps. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lighting (Phong, Blinn-Phong dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini diambil kasus yang memuat lighting (Phong, lalu lighting (Phong, Blinn-Phong dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lighting (Phong dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lighting (Phong, Blinn-Phong harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, lighting (Phong, Blinn-Phong meletakkan bekal bagi seluruh rangkaian keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada lighting (Phong, Blinn-Phong, kekeliruan khas pembaca adalah tertukar antara lighting (Phong dan blinn-Phong, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lighting (Phong — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung lighting (Phong pada subbab ini</li>
    <li>Kerangka: pipeline hibrida meraster visibilitas utama, meray efek pilihan; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lighting (Phong, Blinn-Phong sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — lighting (Phong; blinn-Phong — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lighting (Phong, Blinn-Phong diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lighting (Phong, Blinn-Phong pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lighting (Phong dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada lighting (Phong, Blinn-Phong, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lighting (Phong yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lighting (Phong, Blinn-Phong dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme lighting (Phong, Blinn-Phong langkah demi langkah") dan subbab berikutnya ("Penerapan lighting (Phong, Blinn-Phong pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme lighting (Phong, Blinn-Phong langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, lighting (Phong, Blinn-Phong kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan lighting (Phong, Blinn-Phong pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lighting (Phong, Blinn-Phong sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan lighting (Phong, Blinn-Phong pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lighting (Phong — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan lighting (Phong dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok blinn-Phong pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lighting (Phong, Blinn-Phong, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (lighting (Phong; blinn-Phong) diurai lebih dulu, sebab kekeliruan pada keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lighting (Phong, Blinn-Phong.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lighting (Phong, Blinn-Phong, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini yang memuat lighting (Phong: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada lighting (Phong, Blinn-Phong baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lighting (Phong diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lighting (Phong, Blinn-Phong, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong") dan subbab berikutnya ("Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung lighting (Phong, Blinn-Phong" sebagai bekal masuk; tanpa bekal itu, lighting (Phong, Blinn-Phong kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada lighting (Phong, Blinn-Phong ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (anggaran 16,7 milidetik per bingkai untuk 60 fps); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil lighting (Phong dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang lighting (Phong dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lighting (Phong, Blinn-Phong sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — lighting (Phong; blinn-Phong — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lighting (Phong, Blinn-Phong diringkas oleh pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lighting (Phong, Blinn-Phong pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lighting (Phong dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada lighting (Phong, Blinn-Phong, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lighting (Phong yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lighting (Phong, Blinn-Phong dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan lighting (Phong, Blinn-Phong pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan lighting (Phong, Blinn-Phong pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, lighting (Phong, Blinn-Phong kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lighting (Phong, Blinn-Phong sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lighting (Phong tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan lighting (Phong dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: pipeline hibrida meraster visibilitas utama, meray efek pilihan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lighting (Phong, Blinn-Phong sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — lighting (Phong; blinn-Phong — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lighting (Phong, Blinn-Phong diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lighting (Phong, Blinn-Phong pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lighting (Phong dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada lighting (Phong, Blinn-Phong, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lighting (Phong yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lighting (Phong, Blinn-Phong dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang lighting (Phong, Blinn-Phong" sebagai bekal masuk; tanpa bekal itu, lighting (Phong, Blinn-Phong kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam lighting (Phong, Blinn-Phong", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lighting (Phong, Blinn-Phong sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada lighting (Phong, Blinn-Phong rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lighting (Phong tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam lighting (Phong dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lighting (Phong, Blinn-Phong sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (lighting (Phong; blinn-Phong) diurai lebih dulu, sebab kekeliruan pada keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lighting (Phong, Blinn-Phong diringkas oleh pakem kelompok berikut: anggaran 16,7 milidetik per bingkai untuk 60 fps. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lighting (Phong, Blinn-Phong pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lighting (Phong dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada lighting (Phong, Blinn-Phong, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lighting (Phong yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lighting (Phong, Blinn-Phong dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong") dan subbab berikutnya ("Sintesis sementara mengenai lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan lighting (Phong, Blinn-Phong" sebagai bekal masuk; tanpa bekal itu, lighting (Phong, Blinn-Phong kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai lighting (Phong, Blinn-Phong", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lighting (Phong, Blinn-Phong sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai lighting (Phong, Blinn-Phong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lighting (Phong, Blinn-Phong secara tepat dalam rangkaian keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lighting (Phong — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai lighting (Phong dalam keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini</li>
    <li>Pokok blinn-Phong pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lighting (Phong, Blinn-Phong, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — lighting (Phong; blinn-Phong — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lighting (Phong, Blinn-Phong.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lighting (Phong, Blinn-Phong, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini yang memuat lighting (Phong: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada lighting (Phong, Blinn-Phong baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lighting (Phong diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lighting (Phong, Blinn-Phong, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam lighting (Phong, Blinn-Phong") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam lighting (Phong, Blinn-Phong" sebagai bekal masuk; tanpa bekal itu, lighting (Phong, Blinn-Phong kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan lighting (Phong, Blinn-Phong dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Bukti dan data mengenai PBR: albedo, roughness, metallic". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Bukti dan data mengenai PBR: albedo, roughness, metallic</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic; Penerapan PBR: albedo, roughness, metallic pada kasus nyata; Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai PBR: albedo, roughness, metallic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian bukti dan data mengenai PBR: albedo, roughness, metallic. Pada akhir subbab, pembaca sanggup membedakan PBR: albedo dari roughness dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai PBR: albedo, roughness, metallic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PBR: albedo dalam bukti dan data mengenai PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PBR: albedo, roughness, metallic, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (PBR: albedo; roughness; metallic) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai PBR: albedo, roughness, metallic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PBR: albedo, roughness, metallic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PBR: albedo, roughness, metallic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai PBR: albedo, roughness, metallic yang memuat PBR: albedo: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada PBR: albedo, roughness, metallic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PBR: albedo diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PBR: albedo, roughness, metallic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PBR: albedo, roughness, metallic meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai PBR: albedo, roughness, metallic. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian bukti dan data mengenai PBR: albedo, roughness, metallic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PBR: albedo — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai PBR: albedo, roughness, metallic</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PBR: albedo pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PBR: albedo, roughness, metallic dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — PBR: albedo; roughness; metallic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai PBR: albedo, roughness, metallic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PBR: albedo, roughness, metallic bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PBR: albedo, roughness, metallic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai PBR: albedo, roughness, metallic diambil kasus yang memuat PBR: albedo, lalu PBR: albedo, roughness, metallic dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PBR: albedo dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PBR: albedo, roughness, metallic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan PBR: albedo, roughness, metallic pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai PBR: albedo, roughness, metallic dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan PBR: albedo, roughness, metallic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian bukti dan data mengenai PBR: albedo, roughness, metallic. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PBR: albedo tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PBR: albedo dalam bukti dan data mengenai PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PBR: albedo, roughness, metallic, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Istilah penyusunnya — PBR: albedo; roughness; metallic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PBR: albedo, roughness, metallic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PBR: albedo, roughness, metallic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai PBR: albedo, roughness, metallic yang memuat PBR: albedo: diketahui dan ditanyakan ditulis lebih dulu, pakem anggaran 16,7 milidetik per bingkai untuk 60 fps diterapkan pada PBR: albedo, roughness, metallic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PBR: albedo diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PBR: albedo, roughness, metallic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PBR: albedo, roughness, metallic ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RT Cores Turing 2018 mempercepat ray tracing); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian bukti dan data mengenai PBR: albedo, roughness, metallic. Pada akhir subbab, pembaca sanggup membedakan PBR: albedo dari roughness dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai PBR: albedo, roughness, metallic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai PBR: albedo, roughness, metallic</li>
    <li>Pokok kegagalan model PBR: albedo pada subbab ini</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PBR: albedo, roughness, metallic, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (PBR: albedo; roughness; metallic) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai PBR: albedo, roughness, metallic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PBR: albedo, roughness, metallic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PBR: albedo, roughness, metallic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai PBR: albedo, roughness, metallic yang memuat PBR: albedo: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada PBR: albedo, roughness, metallic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PBR: albedo diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PBR: albedo, roughness, metallic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PBR: albedo, roughness, metallic pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Lumen Unreal Engine 5 mendekati iluminasi global dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian bukti dan data mengenai PBR: albedo, roughness, metallic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PBR: albedo — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PBR: albedo dalam bukti dan data mengenai PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PBR: albedo, roughness, metallic dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (PBR: albedo; roughness; metallic) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai PBR: albedo, roughness, metallic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PBR: albedo, roughness, metallic bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PBR: albedo, roughness, metallic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai PBR: albedo, roughness, metallic diambil kasus yang memuat PBR: albedo, lalu PBR: albedo, roughness, metallic dikerjakan mengikuti pakem anggaran 16,7 milidetik per bingkai untuk 60 fps sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PBR: albedo dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PBR: albedo, roughness, metallic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai PBR: albedo, roughness, metallic dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PBR: albedo, roughness, metallic, kekeliruan khas pembaca adalah tertukar antara PBR: albedo dan roughness, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian bukti dan data mengenai PBR: albedo, roughness, metallic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PBR: albedo — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PBR: albedo dalam bukti dan data mengenai PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PBR: albedo, roughness, metallic sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — PBR: albedo; roughness; metallic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PBR: albedo, roughness, metallic diringkas oleh pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PBR: albedo, roughness, metallic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PBR: albedo dari awal sampai akhir: rumusan soal, penerapan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan pada PBR: albedo, roughness, metallic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PBR: albedo yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PBR: albedo, roughness, metallic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai PBR: albedo, roughness, metallic untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan PBR: albedo, roughness, metallic". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PBR: albedo, roughness, metallic sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PBR: albedo, roughness, metallic rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai PBR: albedo, roughness, metallic. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Contoh penerapan gagasan PBR: albedo, roughness, metallic</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic; Penerapan PBR: albedo, roughness, metallic pada kasus nyata; Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan PBR: albedo, roughness, metallic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian contoh penerapan gagasan PBR: albedo, roughness, metallic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PBR: albedo dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PBR: albedo dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PBR: albedo, roughness, metallic dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — PBR: albedo; roughness; metallic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan PBR: albedo, roughness, metallic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PBR: albedo, roughness, metallic bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PBR: albedo, roughness, metallic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan PBR: albedo, roughness, metallic diambil kasus yang memuat PBR: albedo, lalu PBR: albedo, roughness, metallic dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PBR: albedo dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PBR: albedo, roughness, metallic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PBR: albedo, roughness, metallic meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan PBR: albedo, roughness, metallic. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan PBR: albedo, roughness, metallic dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian contoh penerapan gagasan PBR: albedo, roughness, metallic. Pada akhir subbab, pembaca sanggup membedakan PBR: albedo dari roughness dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan PBR: albedo, roughness, metallic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PBR: albedo pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PBR: albedo, roughness, metallic sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Pembaca dikenalkan pada kosakata pokoknya — PBR: albedo; roughness; metallic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan PBR: albedo, roughness, metallic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PBR: albedo, roughness, metallic diringkas oleh pakem kelompok berikut: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PBR: albedo, roughness, metallic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PBR: albedo dari awal sampai akhir: rumusan soal, penerapan pakem RT Cores Turing 2018 mempercepat ray tracing pada PBR: albedo, roughness, metallic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PBR: albedo yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PBR: albedo, roughness, metallic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PBR: albedo, roughness, metallic dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan PBR: albedo, roughness, metallic pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PBR: albedo, roughness, metallic sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan PBR: albedo, roughness, metallic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian contoh penerapan gagasan PBR: albedo, roughness, metallic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PBR: albedo — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PBR: albedo dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada kasus nyata pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PBR: albedo, roughness, metallic dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — anggaran 16,7 milidetik per bingkai untuk 60 fps. Pembaca dikenalkan pada kosakata pokoknya — PBR: albedo; roughness; metallic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan PBR: albedo, roughness, metallic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PBR: albedo, roughness, metallic bertumpu pada pakem kelompok ini: RT Cores Turing 2018 mempercepat ray tracing. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PBR: albedo, roughness, metallic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan PBR: albedo, roughness, metallic diambil kasus yang memuat PBR: albedo, lalu PBR: albedo, roughness, metallic dikerjakan mengikuti pakem Phong menaungi per piksel; Gouraud per verteks sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PBR: albedo dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PBR: albedo, roughness, metallic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan PBR: albedo, roughness, metallic dengan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PBR: albedo, roughness, metallic, kekeliruan khas pembaca adalah tertukar antara PBR: albedo dan roughness, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian contoh penerapan gagasan PBR: albedo, roughness, metallic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PBR: albedo — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok kegagalan model PBR: albedo pada subbab ini</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PBR: albedo, roughness, metallic, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: RT Cores Turing 2018 mempercepat ray tracing. Pembaca dikenalkan pada kosakata pokoknya — PBR: albedo; roughness; metallic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan PBR: albedo, roughness, metallic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PBR: albedo, roughness, metallic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PBR: albedo, roughness, metallic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan PBR: albedo, roughness, metallic yang memuat PBR: albedo: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada PBR: albedo, roughness, metallic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PBR: albedo diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PBR: albedo, roughness, metallic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Penerapan PBR: albedo, roughness, metallic pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PBR: albedo, roughness, metallic pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian contoh penerapan gagasan PBR: albedo, roughness, metallic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PBR: albedo dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PBR: albedo dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: anggaran 16,7 milidetik per bingkai untuk 60 fps</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PBR: albedo, roughness, metallic, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: anggaran 16,7 milidetik per bingkai untuk 60 fps. Unsur istilah yang menyusunnya (PBR: albedo; roughness; metallic) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan PBR: albedo, roughness, metallic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PBR: albedo, roughness, metallic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PBR: albedo, roughness, metallic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan PBR: albedo, roughness, metallic yang memuat PBR: albedo: diketahui dan ditanyakan ditulis lebih dulu, pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) diterapkan pada PBR: albedo, roughness, metallic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PBR: albedo diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PBR: albedo, roughness, metallic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan PBR: albedo, roughness, metallic. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem RT Cores Turing 2018 mempercepat ray tracing dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian contoh penerapan gagasan PBR: albedo, roughness, metallic. Pada akhir subbab, pembaca sanggup membedakan PBR: albedo dari roughness dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan PBR: albedo, roughness, metallic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PBR: albedo dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); kerangka kerja terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PBR: albedo, roughness, metallic, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: pipeline hibrida meraster visibilitas utama, meray efek pilihan. Unsur istilah yang menyusunnya (PBR: albedo; roughness; metallic) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan PBR: albedo, roughness, metallic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PBR: albedo, roughness, metallic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PBR: albedo, roughness, metallic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan PBR: albedo, roughness, metallic yang memuat PBR: albedo: diketahui dan ditanyakan ditulis lebih dulu, pakem RT Cores Turing 2018 mempercepat ray tracing diterapkan pada PBR: albedo, roughness, metallic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PBR: albedo diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PBR: albedo, roughness, metallic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PBR: albedo, roughness, metallic") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem Phong menaungi per piksel; Gouraud per verteks dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan PBR: albedo, roughness, metallic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PBR: albedo, roughness, metallic secara tepat dalam rangkaian contoh penerapan gagasan PBR: albedo, roughness, metallic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PBR: albedo — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PBR: albedo dalam contoh penerapan gagasan PBR: albedo, roughness, metallic</li>
    <li>Pokok roughness pada subbab ini</li>
    <li>Pokok metallic pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; kerangka kerja terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PBR: albedo, roughness, metallic sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Pembaca dikenalkan pada kosakata pokoknya — PBR: albedo; roughness; metallic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan PBR: albedo, roughness, metallic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PBR: albedo, roughness, metallic diringkas oleh pakem kelompok berikut: RT Cores Turing 2018 mempercepat ray tracing. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PBR: albedo, roughness, metallic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PBR: albedo dari awal sampai akhir: rumusan soal, penerapan pakem Lumen Unreal Engine 5 mendekati iluminasi global pada PBR: albedo, roughness, metallic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PBR: albedo yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PBR: albedo, roughness, metallic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan PBR: albedo, roughness, metallic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PBR: albedo, roughness, metallic" sebagai bekal masuk; tanpa bekal itu, PBR: albedo, roughness, metallic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan PBR: albedo, roughness, metallic untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PBR: albedo, roughness, metallic sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PBR: albedo, roughness, metallic rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan PBR: albedo, roughness, metallic. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RT Cores Turing 2018 mempercepat ray tracing, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lighting: Phong, PBR, dan Global Illumination" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Grafika Komputer dan Rendering). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem anggaran 16,7 milidetik per bingkai untuk 60 fps dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: Phong menaungi per piksel; Gouraud per verteks; dimensi hitung terkait: rendering tertunda memisahkan geometri dan pencahayaan (G-buffer)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Phong menaungi per piksel; Gouraud per verteks. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: Lumen Unreal Engine 5 mendekati iluminasi global. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer) pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: RT Cores Turing 2018 mempercepat ray tracing; kerangka kerja terkait: Lumen Unreal Engine 5 mendekati iluminasi global</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Phong menaungi per piksel; Gouraud per verteks. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: Lumen Unreal Engine 5 mendekati iluminasi global. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination dengan pakem rendering tertunda memisahkan geometri dan pencahayaan (G-buffer); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Lumen Unreal Engine 5 mendekati iluminasi global; kerangka kerja terkait: Phong menaungi per piksel; Gouraud per verteks</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Grafika Komputer dan Rendering — Lumen Unreal Engine 5 mendekati iluminasi global. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: Phong menaungi per piksel; Gouraud per verteks. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem RT Cores Turing 2018 mempercepat ray tracing sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination dengan pakem anggaran 16,7 milidetik per bingkai untuk 60 fps; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: anggaran 16,7 milidetik per bingkai untuk 60 fps; dimensi hitung terkait: RT Cores Turing 2018 mempercepat ray tracing</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Grafika Komputer dan Rendering: Lumen Unreal Engine 5 mendekati iluminasi global. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: Phong menaungi per piksel; Gouraud per verteks. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem pipeline hibrida meraster visibilitas utama, meray efek pilihan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: lighting: Phong, PBR, dan Global Illumination. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Grafika Komputer dan Rendering. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem RT Cores Turing 2018 mempercepat ray tracing; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
