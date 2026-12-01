<h1>Game AI: NPC, Pathfinding, dan Behavior Tree</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> Game AI (NPC: state machine, behavior tree; pathfinding: A, navmesh; movement: steering behavior; flocking); aplikasi (NPC cerdas); aplikasi di industri game. TIDAK membahas AI umum (dibahas di Buku 01-05, rumpun Fondasi AI: Pencarian, Logika, dan Agen)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: telemetri mencatat retensi, churn, dan sesi bermain. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem finite state machine menggerakkan keputusan NPC diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem battle pass menggantikan pembelian satu kali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pengembangan Game: engine menyatukan rendering, fisika, animasi, audio, jaringan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem telemetri mencatat retensi, churn, dan sesi bermain diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem finite state machine menggerakkan keputusan NPC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; dimensi hitung terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem telemetri mencatat retensi, churn, dan sesi bermain dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; kerangka kerja terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Pengembangan Game: ARPU mengukur pendapatan rata-rata per pengguna. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: engine menyatukan rendering, fisika, animasi, audio, jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem finite state machine menggerakkan keputusan NPC diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem telemetri mencatat retensi, churn, dan sesi bermain dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: battle pass menggantikan pembelian satu kali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem telemetri mencatat retensi, churn, dan sesi bermain sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree untuk dipakai pada bab berikutnya, "Studi kasus: flocking) pada sistem nyata". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: game AI: NPC, Pathfinding, dan Behavior Tree dengan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Studi kasus: flocking) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian flocking) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar flocking); Batas keabsahan dan kegagalan model flocking); Sejarah singkat pemahaman tentang flocking). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: flocking) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian flocking) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian studi kasus: flocking) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan flocking) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: flocking) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian flocking) dalam studi kasus: flocking) pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; dimensi hitung terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah flocking), dibaca persis dalam pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Unsur istilah yang menyusunnya (flocking)) diurai lebih dulu, sebab kekeliruan pada studi kasus: flocking) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks flocking).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada flocking), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: flocking) pada sistem nyata yang memuat flocking): diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada flocking) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada flocking) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada flocking), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: flocking) pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, flocking) meletakkan bekal bagi seluruh rangkaian studi kasus: flocking) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem engine menyatukan rendering, fisika, animasi, audio, jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian studi kasus: flocking) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil flocking) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: flocking) pada sistem nyata</li>
    <li>Pokok hubungan dasar flocking) pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: flocking) dipahami mengikuti pakem kelompok Pengembangan Game — battle pass menggantikan pembelian satu kali. Pembaca dikenalkan pada kosakata pokoknya — flocking) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: flocking) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada flocking) bertumpu pada pakem kelompok ini: ARPU mengukur pendapatan rata-rata per pengguna. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal flocking) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: flocking) pada sistem nyata diambil kasus yang memuat flocking), lalu flocking) dikerjakan mengikuti pakem engine menyatukan rendering, fisika, animasi, audio, jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data flocking) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga flocking) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: flocking) pada sistem nyata. Ruang subbab sebelumnya ("Pengertian flocking) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian flocking) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: flocking) pada sistem nyata dengan pakem pengujian black box menilai AI permainan tanpa melihat kode; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada flocking), kekeliruan khas pembaca adalah tertukar antara flocking) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian studi kasus: flocking) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai flocking) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: flocking) pada sistem nyata</li>
    <li>Pokok kegagalan model flocking) pada subbab ini</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti flocking) sebagaimana dirumuskan pakem kelompok Pengembangan Game: ARPU mengukur pendapatan rata-rata per pengguna. Istilah penyusunnya — flocking) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: flocking) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur flocking) diringkas oleh pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi flocking) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus flocking) dari awal sampai akhir: rumusan soal, penerapan pakem telemetri mencatat retensi, churn, dan sesi bermain pada flocking), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data flocking) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang flocking) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: flocking) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar flocking)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar flocking)" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pengujian black box menilai AI permainan tanpa melihat kode; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil flocking) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian studi kasus: flocking) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan flocking) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: flocking) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang flocking) dalam studi kasus: flocking) pada sistem nyata</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; kerangka kerja terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti flocking) sebagaimana dirumuskan pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Pembaca dikenalkan pada kosakata pokoknya — flocking) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: flocking) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur flocking) diringkas oleh pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi flocking) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus flocking) dari awal sampai akhir: rumusan soal, penerapan pakem telemetri mencatat retensi, churn, dan sesi bermain pada flocking), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data flocking) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang flocking) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: flocking) pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model flocking)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model flocking)" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem battle pass menggantikan pembelian satu kali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil flocking) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian studi kasus: flocking) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai flocking) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan flocking) dalam studi kasus: flocking) pada sistem nyata</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah flocking), dibaca persis dalam pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Unsur istilah yang menyusunnya (flocking)) diurai lebih dulu, sebab kekeliruan pada studi kasus: flocking) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: engine menyatukan rendering, fisika, animasi, audio, jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks flocking).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada flocking), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: flocking) pada sistem nyata yang memuat flocking): diketahui dan ditanyakan ditulis lebih dulu, pakem battle pass menggantikan pembelian satu kali diterapkan pada flocking) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada flocking) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada flocking), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: flocking) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang flocking)" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: flocking) pada sistem nyata untuk dipakai pada bab berikutnya, "Pendalaman: aplikasi (NPC cerdas)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem finite state machine menggerakkan keputusan NPC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada flocking) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (engine menyatukan rendering, fisika, animasi, audio, jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pendalaman: aplikasi (NPC cerdas)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian aplikasi (NPC cerdas) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (NPC cerdas); Bukti, data, dan contoh pendukung aplikasi (NPC cerdas); Penerapan aplikasi (NPC cerdas) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi (NPC cerdas) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (NPC cerdas) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian pendalaman: aplikasi (NPC cerdas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (NPC cerdas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (NPC cerdas) dalam pendalaman: aplikasi (NPC cerdas)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (NPC cerdas) dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (NPC cerdas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (NPC cerdas), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (NPC cerdas) bertumpu pada pakem kelompok ini: ARPU mengukur pendapatan rata-rata per pengguna. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (NPC cerdas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (NPC cerdas) diambil kasus yang memuat aplikasi (NPC cerdas), lalu aplikasi (NPC cerdas) dikerjakan mengikuti pakem pengujian black box menilai AI permainan tanpa melihat kode sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (NPC cerdas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (NPC cerdas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (NPC cerdas) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (NPC cerdas) meletakkan bekal bagi seluruh rangkaian pendalaman: aplikasi (NPC cerdas). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (NPC cerdas) dengan pakem battle pass menggantikan pembelian satu kali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian pendalaman: aplikasi (NPC cerdas). Pada akhir subbab, pembaca sanggup membedakan aplikasi (NPC cerdas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi (NPC cerdas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: aplikasi (NPC cerdas)</li>
    <li>Pokok hubungan dasar aplikasi (NPC cerdas) pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; kerangka kerja terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (NPC cerdas) sebagaimana dirumuskan pakem kelompok Pengembangan Game: ARPU mengukur pendapatan rata-rata per pengguna. Unsur istilah yang menyusunnya (aplikasi (NPC cerdas)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (NPC cerdas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (NPC cerdas) diringkas oleh pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (NPC cerdas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (NPC cerdas) dari awal sampai akhir: rumusan soal, penerapan pakem pengujian black box menilai AI permainan tanpa melihat kode pada aplikasi (NPC cerdas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (NPC cerdas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (NPC cerdas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (NPC cerdas) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (NPC cerdas) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (NPC cerdas) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem battle pass menggantikan pembelian satu kali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (NPC cerdas) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (NPC cerdas) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: aplikasi (NPC cerdas). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem finite state machine menggerakkan keputusan NPC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian pendalaman: aplikasi (NPC cerdas). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (NPC cerdas) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: aplikasi (NPC cerdas)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (NPC cerdas) pada subbab ini</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; dimensi hitung terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (NPC cerdas) dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — aplikasi (NPC cerdas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (NPC cerdas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (NPC cerdas) bertumpu pada pakem kelompok ini: battle pass menggantikan pembelian satu kali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (NPC cerdas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (NPC cerdas) diambil kasus yang memuat aplikasi (NPC cerdas), lalu aplikasi (NPC cerdas) dikerjakan mengikuti pakem pengujian black box menilai AI permainan tanpa melihat kode sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (NPC cerdas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (NPC cerdas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (NPC cerdas). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (NPC cerdas)") dan subbab berikutnya ("Penerapan aplikasi (NPC cerdas) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (NPC cerdas) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (NPC cerdas) dengan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi (NPC cerdas) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian pendalaman: aplikasi (NPC cerdas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (NPC cerdas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (NPC cerdas) pada kasus nyata dalam pendalaman: aplikasi (NPC cerdas)</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; kerangka kerja terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (NPC cerdas) dipahami mengikuti pakem kelompok Pengembangan Game — ARPU mengukur pendapatan rata-rata per pengguna. Unsur istilah yang menyusunnya (aplikasi (NPC cerdas)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (NPC cerdas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (NPC cerdas) bertumpu pada pakem kelompok ini: telemetri mencatat retensi, churn, dan sesi bermain. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (NPC cerdas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (NPC cerdas) diambil kasus yang memuat aplikasi (NPC cerdas), lalu aplikasi (NPC cerdas) dikerjakan mengikuti pakem battle pass menggantikan pembelian satu kali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (NPC cerdas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (NPC cerdas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (NPC cerdas) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (NPC cerdas) dengan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (NPC cerdas), kekeliruan khas pembaca adalah tertukar antara aplikasi (NPC cerdas) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian pendalaman: aplikasi (NPC cerdas). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (NPC cerdas) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (NPC cerdas) dalam pendalaman: aplikasi (NPC cerdas)</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (NPC cerdas), dibaca persis dalam pakem kelompok Pengembangan Game: battle pass menggantikan pembelian satu kali. Istilah penyusunnya — aplikasi (NPC cerdas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (NPC cerdas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (NPC cerdas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (NPC cerdas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (NPC cerdas) yang memuat aplikasi (NPC cerdas): diketahui dan ditanyakan ditulis lebih dulu, pakem finite state machine menggerakkan keputusan NPC diterapkan pada aplikasi (NPC cerdas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (NPC cerdas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (NPC cerdas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (NPC cerdas). Ruang subbab sebelumnya ("Penerapan aplikasi (NPC cerdas) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (NPC cerdas) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem telemetri mencatat retensi, churn, dan sesi bermain dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (NPC cerdas) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ARPU mengukur pendapatan rata-rata per pengguna); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian pendalaman: aplikasi (NPC cerdas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (NPC cerdas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (NPC cerdas) dalam pendalaman: aplikasi (NPC cerdas)</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (NPC cerdas), dibaca persis dalam pakem kelompok Pengembangan Game: battle pass menggantikan pembelian satu kali. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (NPC cerdas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (NPC cerdas), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (NPC cerdas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (NPC cerdas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (NPC cerdas) yang memuat aplikasi (NPC cerdas): diketahui dan ditanyakan ditulis lebih dulu, pakem engine menyatukan rendering, fisika, animasi, audio, jaringan diterapkan pada aplikasi (NPC cerdas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (NPC cerdas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (NPC cerdas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (NPC cerdas). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (NPC cerdas)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem finite state machine menggerakkan keputusan NPC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian pendalaman: aplikasi (NPC cerdas). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (NPC cerdas) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (NPC cerdas) dalam pendalaman: aplikasi (NPC cerdas)</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (NPC cerdas), dibaca persis dalam pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Unsur istilah yang menyusunnya (aplikasi (NPC cerdas)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (NPC cerdas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: telemetri mencatat retensi, churn, dan sesi bermain. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (NPC cerdas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (NPC cerdas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (NPC cerdas) yang memuat aplikasi (NPC cerdas): diketahui dan ditanyakan ditulis lebih dulu, pakem battle pass menggantikan pembelian satu kali diterapkan pada aplikasi (NPC cerdas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (NPC cerdas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (NPC cerdas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (NPC cerdas). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aplikasi (NPC cerdas) untuk dipakai pada bab berikutnya, "Studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem ARPU mengukur pendapatan rata-rata per pengguna dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree; Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata; Salah tafsir yang lazim mengenai game AI (NPC: state machine, behavior tree. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok game AI (NPC: state machine tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian game AI (NPC: state machine dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; kerangka kerja terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (game AI (NPC: state machine; behavior tree) diurai lebih dulu, sebab kekeliruan pada studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: telemetri mencatat retensi, churn, dan sesi bermain. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem ARPU mengukur pendapatan rata-rata per pengguna diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, game AI (NPC: state machine, behavior tree meletakkan bekal bagi seluruh rangkaian studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pengujian black box menilai AI permainan tanpa melihat kode dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai game AI (NPC: state machine — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata</li>
    <li>Pokok hubungan dasar game AI (NPC: state machine pada subbab ini</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — game AI (NPC: state machine; behavior tree — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem engine menyatukan rendering, fisika, animasi, audio, jaringan diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pengujian black box menilai AI permainan tanpa melihat kode dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada game AI (NPC: state machine, behavior tree ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ARPU mengukur pendapatan rata-rata per pengguna); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai game AI (NPC: state machine — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan game AI (NPC: state machine dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata</li>
    <li>Pokok behavior tree pada kasus nyata pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — game AI (NPC: state machine; behavior tree — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: telemetri mencatat retensi, churn, dan sesi bermain. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem battle pass menggantikan pembelian satu kali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree") dan subbab berikutnya ("Salah tafsir yang lazim mengenai game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata dengan pakem pengujian black box menilai AI permainan tanpa melihat kode; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada game AI (NPC: state machine, behavior tree, kekeliruan khas pembaca adalah tertukar antara game AI (NPC: state machine dan behavior tree, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok game AI (NPC: state machine tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai game AI (NPC: state machine dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (game AI (NPC: state machine; behavior tree) diurai lebih dulu, sebab kekeliruan pada studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: telemetri mencatat retensi, churn, dan sesi bermain. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem engine menyatukan rendering, fisika, animasi, audio, jaringan diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem ARPU mengukur pendapatan rata-rata per pengguna dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada game AI (NPC: state machine, behavior tree ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (telemetri mencatat retensi, churn, dan sesi bermain); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai game AI (NPC: state machine — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait game AI (NPC: state machine dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti game AI (NPC: state machine, behavior tree sebagaimana dirumuskan pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (game AI (NPC: state machine; behavior tree) diurai lebih dulu, sebab kekeliruan pada studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur game AI (NPC: state machine, behavior tree diringkas oleh pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi game AI (NPC: state machine, behavior tree pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus game AI (NPC: state machine dari awal sampai akhir: rumusan soal, penerapan pakem battle pass menggantikan pembelian satu kali pada game AI (NPC: state machine, behavior tree, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data game AI (NPC: state machine yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang game AI (NPC: state machine, behavior tree dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai game AI (NPC: state machine, behavior tree") dan subbab berikutnya ("Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pengujian black box menilai AI permainan tanpa melihat kode; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil game AI (NPC: state machine, behavior tree sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan game AI (NPC: state machine dari behavior tree dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang game AI (NPC: state machine dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti game AI (NPC: state machine, behavior tree sebagaimana dirumuskan pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — game AI (NPC: state machine; behavior tree — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur game AI (NPC: state machine, behavior tree diringkas oleh pakem kelompok berikut: pengujian black box menilai AI permainan tanpa melihat kode. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi game AI (NPC: state machine, behavior tree pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus game AI (NPC: state machine dari awal sampai akhir: rumusan soal, penerapan pakem battle pass menggantikan pembelian satu kali pada game AI (NPC: state machine, behavior tree, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data game AI (NPC: state machine yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang game AI (NPC: state machine, behavior tree dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree") dan subbab berikutnya ("Sintesis sementara mengenai game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem engine menyatukan rendering, fisika, animasi, audio, jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil game AI (NPC: state machine, behavior tree sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan game AI (NPC: state machine dari behavior tree dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai game AI (NPC: state machine dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; dimensi hitung terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (game AI (NPC: state machine; behavior tree) diurai lebih dulu, sebab kekeliruan pada studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: pengujian black box menilai AI permainan tanpa melihat kode. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem battle pass menggantikan pembelian satu kali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata untuk dipakai pada bab berikutnya, "Game AI (NPC: state machine, behavior tree". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: game AI (NPC: state machine, behavior tree pada sistem nyata dengan pakem telemetri mencatat retensi, churn, dan sesi bermain; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Game AI (NPC: state machine, behavior tree</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree; Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah; Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan game AI (NPC: state machine, behavior tree sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian game AI (NPC: state machine, behavior tree. Pada akhir subbab, pembaca sanggup membedakan game AI (NPC: state machine dari behavior tree dan memilih pendekatan yang tepat untuk masing-masing di dalam game AI (NPC: state machine, behavior tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian game AI (NPC: state machine dalam game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — game AI (NPC: state machine; behavior tree — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di game AI (NPC: state machine, behavior tree, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: battle pass menggantikan pembelian satu kali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi game AI (NPC: state machine, behavior tree diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem telemetri mencatat retensi, churn, dan sesi bermain sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam game AI (NPC: state machine, behavior tree. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, game AI (NPC: state machine, behavior tree meletakkan bekal bagi seluruh rangkaian game AI (NPC: state machine, behavior tree. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan game AI (NPC: state machine, behavior tree dengan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian game AI (NPC: state machine, behavior tree. Pada akhir subbab, pembaca sanggup membedakan game AI (NPC: state machine dari behavior tree dan memilih pendekatan yang tepat untuk masing-masing di dalam game AI (NPC: state machine, behavior tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam game AI (NPC: state machine, behavior tree</li>
    <li>Pokok hubungan dasar game AI (NPC: state machine pada subbab ini</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; kerangka kerja terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti game AI (NPC: state machine, behavior tree sebagaimana dirumuskan pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — game AI (NPC: state machine; behavior tree — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di game AI (NPC: state machine, behavior tree, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur game AI (NPC: state machine, behavior tree diringkas oleh pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi game AI (NPC: state machine, behavior tree pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus game AI (NPC: state machine dari awal sampai akhir: rumusan soal, penerapan pakem telemetri mencatat retensi, churn, dan sesi bermain pada game AI (NPC: state machine, behavior tree, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data game AI (NPC: state machine yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang game AI (NPC: state machine, behavior tree dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini game AI (NPC: state machine, behavior tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem ARPU mengukur pendapatan rata-rata per pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil game AI (NPC: state machine, behavior tree sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada game AI (NPC: state machine, behavior tree rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam game AI (NPC: state machine, behavior tree. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem battle pass menggantikan pembelian satu kali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian game AI (NPC: state machine, behavior tree. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok game AI (NPC: state machine tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme game AI (NPC: state machine dalam game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree langkah demi langkah pada subbab ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (game AI (NPC: state machine; behavior tree) diurai lebih dulu, sebab kekeliruan pada game AI (NPC: state machine, behavior tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: battle pass menggantikan pembelian satu kali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi game AI (NPC: state machine, behavior tree diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem pengujian black box menilai AI permainan tanpa melihat kode sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini game AI (NPC: state machine, behavior tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree") dan subbab berikutnya ("Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan game AI (NPC: state machine, behavior tree dengan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada game AI (NPC: state machine, behavior tree, kekeliruan khas pembaca adalah tertukar antara game AI (NPC: state machine dan behavior tree, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian game AI (NPC: state machine, behavior tree. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok game AI (NPC: state machine tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan game AI (NPC: state machine dalam game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada kasus nyata pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti game AI (NPC: state machine, behavior tree sebagaimana dirumuskan pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — game AI (NPC: state machine; behavior tree — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam game AI (NPC: state machine, behavior tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur game AI (NPC: state machine, behavior tree diringkas oleh pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi game AI (NPC: state machine, behavior tree pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus game AI (NPC: state machine dari awal sampai akhir: rumusan soal, penerapan pakem pengujian black box menilai AI permainan tanpa melihat kode pada game AI (NPC: state machine, behavior tree, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data game AI (NPC: state machine yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang game AI (NPC: state machine, behavior tree dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem engine menyatukan rendering, fisika, animasi, audio, jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil game AI (NPC: state machine, behavior tree sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada game AI (NPC: state machine, behavior tree rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam game AI (NPC: state machine, behavior tree. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ARPU mengukur pendapatan rata-rata per pengguna, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian game AI (NPC: state machine, behavior tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai game AI (NPC: state machine — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait game AI (NPC: state machine dalam game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (game AI (NPC: state machine; behavior tree) diurai lebih dulu, sebab kekeliruan pada game AI (NPC: state machine, behavior tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: battle pass menggantikan pembelian satu kali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi game AI (NPC: state machine, behavior tree diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem pengujian black box menilai AI permainan tanpa melihat kode sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan game AI (NPC: state machine, behavior tree dengan pakem ARPU mengukur pendapatan rata-rata per pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian game AI (NPC: state machine, behavior tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai game AI (NPC: state machine — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai game AI (NPC: state machine dalam game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; kerangka kerja terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — game AI (NPC: state machine; behavior tree — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di game AI (NPC: state machine, behavior tree, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: telemetri mencatat retensi, churn, dan sesi bermain. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang game AI (NPC: state machine, behavior tree yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem battle pass menggantikan pembelian satu kali diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini game AI (NPC: state machine, behavior tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal game AI (NPC: state machine, behavior tree untuk dipakai pada bab berikutnya, "Model teoretis untuk pathfinding: A, navmesh". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem ARPU mengukur pendapatan rata-rata per pengguna dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Model teoretis untuk pathfinding: A, navmesh</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian pathfinding: A, navmesh dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pathfinding: A, navmesh; Mekanisme pathfinding: A, navmesh langkah demi langkah; Pertanyaan terbuka terkait pathfinding: A, navmesh. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk pathfinding: A, navmesh sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pathfinding: A, navmesh dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian model teoretis untuk pathfinding: A, navmesh. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pathfinding: A tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pathfinding: A dalam model teoretis untuk pathfinding: A, navmesh</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pathfinding: A, navmesh sebagaimana dirumuskan pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Pembaca dikenalkan pada kosakata pokoknya — pathfinding: A; navmesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk pathfinding: A, navmesh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pathfinding: A, navmesh diringkas oleh pakem kelompok berikut: engine menyatukan rendering, fisika, animasi, audio, jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pathfinding: A, navmesh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pathfinding: A dari awal sampai akhir: rumusan soal, penerapan pakem ARPU mengukur pendapatan rata-rata per pengguna pada pathfinding: A, navmesh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pathfinding: A yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pathfinding: A, navmesh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk pathfinding: A, navmesh. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pathfinding: A, navmesh meletakkan bekal bagi seluruh rangkaian model teoretis untuk pathfinding: A, navmesh. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar pathfinding: A, navmesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem battle pass menggantikan pembelian satu kali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pathfinding: A, navmesh sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pathfinding: A, navmesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian model teoretis untuk pathfinding: A, navmesh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pathfinding: A — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk pathfinding: A, navmesh</li>
    <li>Pokok hubungan dasar pathfinding: A pada subbab ini</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pathfinding: A, navmesh dipahami mengikuti pakem kelompok Pengembangan Game — telemetri mencatat retensi, churn, dan sesi bermain. Pembaca dikenalkan pada kosakata pokoknya — pathfinding: A; navmesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk pathfinding: A, navmesh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pathfinding: A, navmesh bertumpu pada pakem kelompok ini: ARPU mengukur pendapatan rata-rata per pengguna. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pathfinding: A, navmesh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk pathfinding: A, navmesh diambil kasus yang memuat pathfinding: A, lalu pathfinding: A, navmesh dikerjakan mengikuti pakem engine menyatukan rendering, fisika, animasi, audio, jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pathfinding: A dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pathfinding: A, navmesh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk pathfinding: A, navmesh dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian pathfinding: A, navmesh dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme pathfinding: A, navmesh langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pathfinding: A, navmesh dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme pathfinding: A, navmesh langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan model teoretis untuk pathfinding: A, navmesh dengan pakem battle pass menggantikan pembelian satu kali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pathfinding: A, navmesh, kekeliruan khas pembaca adalah tertukar antara pathfinding: A dan navmesh, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme pathfinding: A, navmesh langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian model teoretis untuk pathfinding: A, navmesh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pathfinding: A — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pathfinding: A dalam model teoretis untuk pathfinding: A, navmesh</li>
    <li>Pokok navmesh langkah demi langkah pada subbab ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pathfinding: A, navmesh sebagaimana dirumuskan pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Unsur istilah yang menyusunnya (pathfinding: A; navmesh) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk pathfinding: A, navmesh umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pathfinding: A, navmesh diringkas oleh pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pathfinding: A, navmesh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pathfinding: A dari awal sampai akhir: rumusan soal, penerapan pakem pengujian black box menilai AI permainan tanpa melihat kode pada pathfinding: A, navmesh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pathfinding: A yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pathfinding: A, navmesh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk pathfinding: A, navmesh. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pathfinding: A, navmesh") dan subbab berikutnya ("Pertanyaan terbuka terkait pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar pathfinding: A, navmesh" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pathfinding: A, navmesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem finite state machine menggerakkan keputusan NPC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pathfinding: A, navmesh sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pathfinding: A, navmesh rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk pathfinding: A, navmesh. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem battle pass menggantikan pembelian satu kali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait pathfinding: A, navmesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian model teoretis untuk pathfinding: A, navmesh. Pada akhir subbab, pembaca sanggup membedakan pathfinding: A dari navmesh dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk pathfinding: A, navmesh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pathfinding: A dalam model teoretis untuk pathfinding: A, navmesh</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pathfinding: A, navmesh, dibaca persis dalam pakem kelompok Pengembangan Game: engine menyatukan rendering, fisika, animasi, audio, jaringan. Istilah penyusunnya — pathfinding: A; navmesh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk pathfinding: A, navmesh. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pathfinding: A, navmesh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pathfinding: A, navmesh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk pathfinding: A, navmesh yang memuat pathfinding: A: diketahui dan ditanyakan ditulis lebih dulu, pakem finite state machine menggerakkan keputusan NPC diterapkan pada pathfinding: A, navmesh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pathfinding: A diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pathfinding: A, navmesh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk pathfinding: A, navmesh. Ruang subbab sebelumnya ("Mekanisme pathfinding: A, navmesh langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pathfinding: A, navmesh langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pathfinding: A, navmesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pengujian black box menilai AI permainan tanpa melihat kode dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang pathfinding: A, navmesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian model teoretis untuk pathfinding: A, navmesh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pathfinding: A — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pathfinding: A dalam model teoretis untuk pathfinding: A, navmesh</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pathfinding: A, navmesh sebagaimana dirumuskan pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Pembaca dikenalkan pada kosakata pokoknya — pathfinding: A; navmesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk pathfinding: A, navmesh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pathfinding: A, navmesh diringkas oleh pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pathfinding: A, navmesh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pathfinding: A dari awal sampai akhir: rumusan soal, penerapan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan pada pathfinding: A, navmesh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pathfinding: A yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pathfinding: A, navmesh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk pathfinding: A, navmesh. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pathfinding: A, navmesh") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pathfinding: A, navmesh" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pathfinding: A, navmesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem battle pass menggantikan pembelian satu kali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pathfinding: A, navmesh sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan pathfinding: A, navmesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian model teoretis untuk pathfinding: A, navmesh. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pathfinding: A tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pathfinding: A dalam model teoretis untuk pathfinding: A, navmesh</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pathfinding: A, navmesh, dibaca persis dalam pakem kelompok Pengembangan Game: engine menyatukan rendering, fisika, animasi, audio, jaringan. Unsur istilah yang menyusunnya (pathfinding: A; navmesh) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk pathfinding: A, navmesh umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pathfinding: A, navmesh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pathfinding: A, navmesh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk pathfinding: A, navmesh yang memuat pathfinding: A: diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada pathfinding: A, navmesh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pathfinding: A diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pathfinding: A, navmesh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk pathfinding: A, navmesh dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pathfinding: A, navmesh" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk pathfinding: A, navmesh untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada flocking)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem telemetri mencatat retensi, churn, dan sesi bermain dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pathfinding: A, navmesh ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (finite state machine menggerakkan keputusan NPC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada flocking)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian flocking) dan kedudukannya dalam bab ini; Mekanisme flocking) langkah demi langkah; Penerapan flocking) pada kasus nyata; Batas keabsahan dan kegagalan model flocking). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada flocking) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian flocking) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian besaran dan hubungan kunci pada flocking). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok flocking) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian flocking) dalam besaran dan hubungan kunci pada flocking)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: flocking) dipahami mengikuti pakem kelompok Pengembangan Game — battle pass menggantikan pembelian satu kali. Unsur istilah yang menyusunnya (flocking)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada flocking) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada flocking) bertumpu pada pakem kelompok ini: finite state machine menggerakkan keputusan NPC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal flocking) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada flocking) diambil kasus yang memuat flocking), lalu flocking) dikerjakan mengikuti pakem telemetri mencatat retensi, churn, dan sesi bermain sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data flocking) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga flocking) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada flocking). Ruang subbab berikutnya ("Mekanisme flocking) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, flocking) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada flocking). Ke depan, hasilnya diteruskan ke "Mekanisme flocking) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada flocking) dengan pakem ARPU mengukur pendapatan rata-rata per pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme flocking) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian besaran dan hubungan kunci pada flocking). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil flocking) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme flocking) langkah demi langkah dalam besaran dan hubungan kunci pada flocking)</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah flocking), dibaca persis dalam pakem kelompok Pengembangan Game: battle pass menggantikan pembelian satu kali. Unsur istilah yang menyusunnya (flocking)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada flocking) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks flocking).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada flocking), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada flocking) yang memuat flocking): diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada flocking) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada flocking) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada flocking), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada flocking) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian flocking) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan flocking) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian flocking) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan flocking) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem telemetri mencatat retensi, churn, dan sesi bermain dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada flocking) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (finite state machine menggerakkan keputusan NPC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan flocking) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian besaran dan hubungan kunci pada flocking). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil flocking) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan flocking) pada kasus nyata dalam besaran dan hubungan kunci pada flocking)</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; dimensi hitung terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti flocking) sebagaimana dirumuskan pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — flocking) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada flocking). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur flocking) diringkas oleh pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi flocking) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus flocking) dari awal sampai akhir: rumusan soal, penerapan pakem pengujian black box menilai AI permainan tanpa melihat kode pada flocking), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data flocking) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang flocking) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada flocking) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme flocking) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme flocking) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem telemetri mencatat retensi, churn, dan sesi bermain; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil flocking) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada flocking) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada flocking). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ARPU mengukur pendapatan rata-rata per pengguna, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian besaran dan hubungan kunci pada flocking). Pada akhir subbab, pembaca sanggup membedakan flocking) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada flocking).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada flocking)</li>
    <li>Pokok kegagalan model flocking) pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; kerangka kerja terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah flocking), dibaca persis dalam pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Unsur istilah yang menyusunnya (flocking)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada flocking) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks flocking).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada flocking), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada flocking) yang memuat flocking): diketahui dan ditanyakan ditulis lebih dulu, pakem battle pass menggantikan pembelian satu kali diterapkan pada flocking) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada flocking) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada flocking), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada flocking). Ruang subbab sebelumnya ("Penerapan flocking) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan flocking) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem finite state machine menggerakkan keputusan NPC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian besaran dan hubungan kunci pada flocking). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai flocking) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait flocking) dalam besaran dan hubungan kunci pada flocking)</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah flocking), dibaca persis dalam pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Pembaca dikenalkan pada kosakata pokoknya — flocking) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada flocking), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks flocking).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada flocking), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada flocking) yang memuat flocking): diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada flocking) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada flocking) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada flocking), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada flocking). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model flocking)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model flocking)" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem finite state machine menggerakkan keputusan NPC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian besaran dan hubungan kunci pada flocking). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil flocking) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang flocking) dalam besaran dan hubungan kunci pada flocking)</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: flocking) dipahami mengikuti pakem kelompok Pengembangan Game — ARPU mengukur pendapatan rata-rata per pengguna. Pembaca dikenalkan pada kosakata pokoknya — flocking) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada flocking), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada flocking) bertumpu pada pakem kelompok ini: telemetri mencatat retensi, churn, dan sesi bermain. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal flocking) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada flocking) diambil kasus yang memuat flocking), lalu flocking) dikerjakan mengikuti pakem battle pass menggantikan pembelian satu kali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data flocking) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga flocking) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada flocking) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait flocking)") dan subbab berikutnya ("Sintesis sementara mengenai flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait flocking)" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada flocking) dengan pakem finite state machine menggerakkan keputusan NPC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian besaran dan hubungan kunci pada flocking). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai flocking) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai flocking) dalam besaran dan hubungan kunci pada flocking)</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti flocking) sebagaimana dirumuskan pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Pembaca dikenalkan pada kosakata pokoknya — flocking) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada flocking), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur flocking) diringkas oleh pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi flocking) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus flocking) dari awal sampai akhir: rumusan soal, penerapan pakem pengujian black box menilai AI permainan tanpa melihat kode pada flocking), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data flocking) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang flocking) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada flocking). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang flocking)" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada flocking) untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi di industri game dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem ARPU mengukur pendapatan rata-rata per pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil flocking) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Keterkaitan aplikasi di industri game dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian aplikasi di industri game dan kedudukannya dalam bab ini; Mekanisme aplikasi di industri game langkah demi langkah; Pertanyaan terbuka terkait aplikasi di industri game; Sejarah singkat pemahaman tentang aplikasi di industri game. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi di industri game dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri game dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri game secara tepat dalam rangkaian keterkaitan aplikasi di industri game dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri game dalam keterkaitan aplikasi di industri game dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; dimensi hitung terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri game, dibaca persis dalam pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Istilah penyusunnya — aplikasi di industri game — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi di industri game dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengujian black box menilai AI permainan tanpa melihat kode. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri game.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri game, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di industri game dengan bahasan lain di buku ini yang memuat aplikasi di industri game: diketahui dan ditanyakan ditulis lebih dulu, pakem engine menyatukan rendering, fisika, animasi, audio, jaringan diterapkan pada aplikasi di industri game baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri game, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di industri game dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Mekanisme aplikasi di industri game langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri game meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi di industri game dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di industri game langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem ARPU mengukur pendapatan rata-rata per pengguna dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri game langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri game secara tepat dalam rangkaian keterkaitan aplikasi di industri game dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri game tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri game langkah demi langkah dalam keterkaitan aplikasi di industri game dengan bahasan lain di buku ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; kerangka kerja terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri game dipahami mengikuti pakem kelompok Pengembangan Game — engine menyatukan rendering, fisika, animasi, audio, jaringan. Unsur istilah yang menyusunnya (aplikasi di industri game) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi di industri game dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri game bertumpu pada pakem kelompok ini: finite state machine menggerakkan keputusan NPC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri game dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi di industri game dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi di industri game, lalu aplikasi di industri game dikerjakan mengikuti pakem ARPU mengukur pendapatan rata-rata per pengguna sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri game harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di industri game dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian aplikasi di industri game dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri game") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri game dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri game kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di industri game", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi di industri game dengan bahasan lain di buku ini dengan pakem telemetri mencatat retensi, churn, dan sesi bermain; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di industri game, kekeliruan khas pembaca adalah tertukar antara aplikasi di industri game dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi di industri game</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri game secara tepat dalam rangkaian keterkaitan aplikasi di industri game dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri game dalam keterkaitan aplikasi di industri game dengan bahasan lain di buku ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; kerangka kerja terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di industri game dipahami mengikuti pakem kelompok Pengembangan Game — pengujian black box menilai AI permainan tanpa melihat kode. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri game — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi di industri game dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di industri game bertumpu pada pakem kelompok ini: engine menyatukan rendering, fisika, animasi, audio, jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di industri game dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi di industri game dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi di industri game, lalu aplikasi di industri game dikerjakan mengikuti pakem telemetri mencatat retensi, churn, dan sesi bermain sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di industri game dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di industri game harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di industri game dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri game langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri game") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di industri game langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri game kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di industri game", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi di industri game dengan bahasan lain di buku ini dengan pakem ARPU mengukur pendapatan rata-rata per pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri game</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri game secara tepat dalam rangkaian keterkaitan aplikasi di industri game dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri game dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi di industri game dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri game dalam keterkaitan aplikasi di industri game dengan bahasan lain di buku ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; kerangka kerja terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri game, dibaca persis dalam pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Istilah penyusunnya — aplikasi di industri game — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi di industri game dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri game.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri game, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di industri game dengan bahasan lain di buku ini yang memuat aplikasi di industri game: diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada aplikasi di industri game baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri game, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di industri game dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri game") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri game") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di industri game" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri game kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri game", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem battle pass menggantikan pembelian satu kali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi di industri game</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri game secara tepat dalam rangkaian keterkaitan aplikasi di industri game dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri game dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri game dalam keterkaitan aplikasi di industri game dengan bahasan lain di buku ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; dimensi hitung terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri game sebagaimana dirumuskan pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Unsur istilah yang menyusunnya (aplikasi di industri game) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi di industri game dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri game diringkas oleh pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri game pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri game dari awal sampai akhir: rumusan soal, penerapan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan pada aplikasi di industri game, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri game dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di industri game dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri game") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di industri game" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri game kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi di industri game dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang flocking)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem battle pass menggantikan pembelian satu kali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri game sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Salah tafsir yang lazim tentang flocking)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui besaran penentu dan hubungan dasar flocking); Mekanisme flocking) langkah demi langkah; Bukti, data, dan contoh pendukung flocking); Batas keabsahan dan kegagalan model flocking). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang flocking) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian salah tafsir yang lazim tentang flocking). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai flocking) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang flocking)</li>
    <li>Pokok hubungan dasar flocking) pada subbab ini</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; kerangka kerja terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti flocking) sebagaimana dirumuskan pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Pembaca dikenalkan pada kosakata pokoknya — flocking) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang flocking), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur flocking) diringkas oleh pakem kelompok berikut: engine menyatukan rendering, fisika, animasi, audio, jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi flocking) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus flocking) dari awal sampai akhir: rumusan soal, penerapan pakem finite state machine menggerakkan keputusan NPC pada flocking), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data flocking) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang flocking) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang flocking). Ruang subbab berikutnya ("Mekanisme flocking) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, flocking) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang flocking). Ke depan, hasilnya diteruskan ke "Mekanisme flocking) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem battle pass menggantikan pembelian satu kali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil flocking) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada flocking) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang flocking). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme flocking) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian salah tafsir yang lazim tentang flocking). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok flocking) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme flocking) langkah demi langkah dalam salah tafsir yang lazim tentang flocking)</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: flocking) dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — flocking) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang flocking), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada flocking) bertumpu pada pakem kelompok ini: telemetri mencatat retensi, churn, dan sesi bermain. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal flocking) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang flocking) diambil kasus yang memuat flocking), lalu flocking) dikerjakan mengikuti pakem battle pass menggantikan pembelian satu kali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data flocking) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga flocking) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang flocking) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar flocking)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar flocking)" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang flocking) dengan pakem ARPU mengukur pendapatan rata-rata per pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada flocking), kekeliruan khas pembaca adalah tertukar antara flocking) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian salah tafsir yang lazim tentang flocking). Pada akhir subbab, pembaca sanggup membedakan flocking) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang flocking).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang flocking)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung flocking) pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti flocking) sebagaimana dirumuskan pakem kelompok Pengembangan Game: battle pass menggantikan pembelian satu kali. Unsur istilah yang menyusunnya (flocking)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang flocking) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur flocking) diringkas oleh pakem kelompok berikut: engine menyatukan rendering, fisika, animasi, audio, jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi flocking) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus flocking) dari awal sampai akhir: rumusan soal, penerapan pakem telemetri mencatat retensi, churn, dan sesi bermain pada flocking), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data flocking) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang flocking) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang flocking) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme flocking) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme flocking) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem ARPU mengukur pendapatan rata-rata per pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil flocking) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian salah tafsir yang lazim tentang flocking). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai flocking) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang flocking)</li>
    <li>Pokok kegagalan model flocking) pada subbab ini</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: flocking) dipahami mengikuti pakem kelompok Pengembangan Game — engine menyatukan rendering, fisika, animasi, audio, jaringan. Istilah penyusunnya — flocking) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang flocking). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada flocking) bertumpu pada pakem kelompok ini: telemetri mencatat retensi, churn, dan sesi bermain. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal flocking) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang flocking) diambil kasus yang memuat flocking), lalu flocking) dikerjakan mengikuti pakem battle pass menggantikan pembelian satu kali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data flocking) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga flocking) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang flocking). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung flocking)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung flocking)" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang flocking) dengan pakem finite state machine menggerakkan keputusan NPC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian salah tafsir yang lazim tentang flocking). Pada akhir subbab, pembaca sanggup membedakan flocking) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang flocking).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai flocking) dalam salah tafsir yang lazim tentang flocking)</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti flocking) sebagaimana dirumuskan pakem kelompok Pengembangan Game: engine menyatukan rendering, fisika, animasi, audio, jaringan. Pembaca dikenalkan pada kosakata pokoknya — flocking) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang flocking), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur flocking) diringkas oleh pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi flocking) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus flocking) dari awal sampai akhir: rumusan soal, penerapan pakem telemetri mencatat retensi, churn, dan sesi bermain pada flocking), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data flocking) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang flocking) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang flocking). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model flocking)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model flocking)" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem battle pass menggantikan pembelian satu kali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil flocking) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada flocking) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang flocking). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ARPU mengukur pendapatan rata-rata per pengguna, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian salah tafsir yang lazim tentang flocking). Pada akhir subbab, pembaca sanggup membedakan flocking) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang flocking).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam flocking) dalam salah tafsir yang lazim tentang flocking)</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; kerangka kerja terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah flocking), dibaca persis dalam pakem kelompok Pengembangan Game: battle pass menggantikan pembelian satu kali. Pembaca dikenalkan pada kosakata pokoknya — flocking) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang flocking), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks flocking).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada flocking), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang flocking) yang memuat flocking): diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada flocking) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada flocking) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada flocking), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang flocking) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai flocking)" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang flocking) untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi (NPC cerdas) pada sistem nyata". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem engine menyatukan rendering, fisika, animasi, audio, jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Studi kasus: aplikasi (NPC cerdas) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian aplikasi (NPC cerdas) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (NPC cerdas); Mekanisme aplikasi (NPC cerdas) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (NPC cerdas). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi (NPC cerdas) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (NPC cerdas) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (NPC cerdas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (NPC cerdas) dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (NPC cerdas), dibaca persis dalam pakem kelompok Pengembangan Game: ARPU mengukur pendapatan rata-rata per pengguna. Istilah penyusunnya — aplikasi (NPC cerdas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (NPC cerdas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (NPC cerdas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (NPC cerdas) pada sistem nyata yang memuat aplikasi (NPC cerdas): diketahui dan ditanyakan ditulis lebih dulu, pakem battle pass menggantikan pembelian satu kali diterapkan pada aplikasi (NPC cerdas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (NPC cerdas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (NPC cerdas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (NPC cerdas) meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem telemetri mencatat retensi, churn, dan sesi bermain dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (NPC cerdas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata</li>
    <li>Pokok hubungan dasar aplikasi (NPC cerdas) pada subbab ini</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; kerangka kerja terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (NPC cerdas), dibaca persis dalam pakem kelompok Pengembangan Game: battle pass menggantikan pembelian satu kali. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (NPC cerdas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (NPC cerdas) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (NPC cerdas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (NPC cerdas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (NPC cerdas) pada sistem nyata yang memuat aplikasi (NPC cerdas): diketahui dan ditanyakan ditulis lebih dulu, pakem engine menyatukan rendering, fisika, animasi, audio, jaringan diterapkan pada aplikasi (NPC cerdas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (NPC cerdas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (NPC cerdas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Ruang subbab sebelumnya ("Pengertian aplikasi (NPC cerdas) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi (NPC cerdas) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (NPC cerdas) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (NPC cerdas) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem telemetri mencatat retensi, churn, dan sesi bermain dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (NPC cerdas) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (finite state machine menggerakkan keputusan NPC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi (NPC cerdas) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi (NPC cerdas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (NPC cerdas) langkah demi langkah dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (NPC cerdas), dibaca persis dalam pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Unsur istilah yang menyusunnya (aplikasi (NPC cerdas)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (NPC cerdas) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: telemetri mencatat retensi, churn, dan sesi bermain. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (NPC cerdas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (NPC cerdas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (NPC cerdas) pada sistem nyata yang memuat aplikasi (NPC cerdas): diketahui dan ditanyakan ditulis lebih dulu, pakem ARPU mengukur pendapatan rata-rata per pengguna diterapkan pada aplikasi (NPC cerdas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (NPC cerdas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (NPC cerdas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (NPC cerdas)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem finite state machine menggerakkan keputusan NPC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (NPC cerdas) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (telemetri mencatat retensi, churn, dan sesi bermain); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (NPC cerdas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (NPC cerdas) pada subbab ini</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; dimensi hitung terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (NPC cerdas), dibaca persis dalam pakem kelompok Pengembangan Game: ARPU mengukur pendapatan rata-rata per pengguna. Unsur istilah yang menyusunnya (aplikasi (NPC cerdas)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (NPC cerdas) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (NPC cerdas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (NPC cerdas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (NPC cerdas) pada sistem nyata yang memuat aplikasi (NPC cerdas): diketahui dan ditanyakan ditulis lebih dulu, pakem engine menyatukan rendering, fisika, animasi, audio, jaringan diterapkan pada aplikasi (NPC cerdas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (NPC cerdas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (NPC cerdas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme aplikasi (NPC cerdas) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi (NPC cerdas) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (NPC cerdas) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (NPC cerdas) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem finite state machine menggerakkan keputusan NPC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan aplikasi (NPC cerdas) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (NPC cerdas) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (NPC cerdas) pada kasus nyata dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; kerangka kerja terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (NPC cerdas) dipahami mengikuti pakem kelompok Pengembangan Game — telemetri mencatat retensi, churn, dan sesi bermain. Unsur istilah yang menyusunnya (aplikasi (NPC cerdas)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (NPC cerdas) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (NPC cerdas) bertumpu pada pakem kelompok ini: pengujian black box menilai AI permainan tanpa melihat kode. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (NPC cerdas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi (NPC cerdas) pada sistem nyata diambil kasus yang memuat aplikasi (NPC cerdas), lalu aplikasi (NPC cerdas) dikerjakan mengikuti pakem engine menyatukan rendering, fisika, animasi, audio, jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (NPC cerdas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (NPC cerdas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi (NPC cerdas) pada sistem nyata dengan pakem finite state machine menggerakkan keputusan NPC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (NPC cerdas), kekeliruan khas pembaca adalah tertukar antara aplikasi (NPC cerdas) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Batas keabsahan dan kegagalan model aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (NPC cerdas) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata</li>
    <li>Pokok kegagalan model aplikasi (NPC cerdas) pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; kerangka kerja terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (NPC cerdas), dibaca persis dalam pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (NPC cerdas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (NPC cerdas) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (NPC cerdas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (NPC cerdas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (NPC cerdas) pada sistem nyata yang memuat aplikasi (NPC cerdas): diketahui dan ditanyakan ditulis lebih dulu, pakem engine menyatukan rendering, fisika, animasi, audio, jaringan diterapkan pada aplikasi (NPC cerdas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (NPC cerdas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (NPC cerdas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (NPC cerdas) pada sistem nyata. Ruang subbab sebelumnya ("Penerapan aplikasi (NPC cerdas) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (NPC cerdas) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi (NPC cerdas) pada sistem nyata untuk dipakai pada bab berikutnya, "Teknik analisis terkait aplikasi di industri game". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem finite state machine menggerakkan keputusan NPC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Teknik analisis terkait aplikasi di industri game</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian aplikasi di industri game dan kedudukannya dalam bab ini; Mekanisme aplikasi di industri game langkah demi langkah; Salah tafsir yang lazim mengenai aplikasi di industri game; Teknik pengukuran yang terkait dengan aplikasi di industri game. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait aplikasi di industri game sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri game dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri game secara tepat dalam rangkaian teknik analisis terkait aplikasi di industri game. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri game dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi di industri game.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri game dalam teknik analisis terkait aplikasi di industri game</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri game sebagaimana dirumuskan pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Unsur istilah yang menyusunnya (aplikasi di industri game) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi di industri game umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri game diringkas oleh pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri game pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri game dari awal sampai akhir: rumusan soal, penerapan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan pada aplikasi di industri game, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri game dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi di industri game. Ruang subbab berikutnya ("Mekanisme aplikasi di industri game langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri game meletakkan bekal bagi seluruh rangkaian teknik analisis terkait aplikasi di industri game. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di industri game langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem ARPU mengukur pendapatan rata-rata per pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri game sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri game langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri game secara tepat dalam rangkaian teknik analisis terkait aplikasi di industri game. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri game langkah demi langkah dalam teknik analisis terkait aplikasi di industri game</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; kerangka kerja terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri game, dibaca persis dalam pakem kelompok Pengembangan Game: ARPU mengukur pendapatan rata-rata per pengguna. Unsur istilah yang menyusunnya (aplikasi di industri game) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi di industri game umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri game.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri game, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi di industri game yang memuat aplikasi di industri game: diketahui dan ditanyakan ditulis lebih dulu, pakem engine menyatukan rendering, fisika, animasi, audio, jaringan diterapkan pada aplikasi di industri game baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri game, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi di industri game. Ruang subbab sebelumnya ("Pengertian aplikasi di industri game dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri game") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri game dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri game kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri game", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem battle pass menggantikan pembelian satu kali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri game ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (finite state machine menggerakkan keputusan NPC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri game</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri game secara tepat dalam rangkaian teknik analisis terkait aplikasi di industri game. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri game dalam teknik analisis terkait aplikasi di industri game</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri game, dibaca persis dalam pakem kelompok Pengembangan Game: engine menyatukan rendering, fisika, animasi, audio, jaringan. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri game — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi di industri game, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri game.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri game, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi di industri game yang memuat aplikasi di industri game: diketahui dan ditanyakan ditulis lebih dulu, pakem telemetri mencatat retensi, churn, dan sesi bermain diterapkan pada aplikasi di industri game baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri game, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi di industri game. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri game langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri game") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di industri game langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri game kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di industri game", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem battle pass menggantikan pembelian satu kali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri game ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (finite state machine menggerakkan keputusan NPC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi di industri game</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri game secara tepat dalam rangkaian teknik analisis terkait aplikasi di industri game. Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri game dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi di industri game.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri game dalam teknik analisis terkait aplikasi di industri game</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; kerangka kerja terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri game, dibaca persis dalam pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri game — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi di industri game, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri game.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri game, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi di industri game yang memuat aplikasi di industri game: diketahui dan ditanyakan ditulis lebih dulu, pakem battle pass menggantikan pembelian satu kali diterapkan pada aplikasi di industri game baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri game diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri game, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi di industri game. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri game") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri game") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri game" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri game kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di industri game", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem engine menyatukan rendering, fisika, animasi, audio, jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri game ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (finite state machine menggerakkan keputusan NPC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di industri game</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri game secara tepat dalam rangkaian teknik analisis terkait aplikasi di industri game. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri game — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri game dalam teknik analisis terkait aplikasi di industri game</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di industri game sebagaimana dirumuskan pakem kelompok Pengembangan Game: battle pass menggantikan pembelian satu kali. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di industri game — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi di industri game, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di industri game diringkas oleh pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di industri game pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di industri game dari awal sampai akhir: rumusan soal, penerapan pakem telemetri mencatat retensi, churn, dan sesi bermain pada aplikasi di industri game, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di industri game yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di industri game dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi di industri game. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri game") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di industri game" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri game kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait aplikasi di industri game untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada flocking)". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem engine menyatukan rendering, fisika, animasi, audio, jaringan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di industri game sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Parameter penentu dan sensitivitasnya pada flocking)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian flocking) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar flocking); Penerapan flocking) pada kasus nyata; Pertanyaan terbuka terkait flocking). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada flocking) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian flocking) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada flocking). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil flocking) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian flocking) dalam parameter penentu dan sensitivitasnya pada flocking)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: flocking) dipahami mengikuti pakem kelompok Pengembangan Game — engine menyatukan rendering, fisika, animasi, audio, jaringan. Pembaca dikenalkan pada kosakata pokoknya — flocking) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada flocking), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada flocking) bertumpu pada pakem kelompok ini: finite state machine menggerakkan keputusan NPC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal flocking) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada flocking) diambil kasus yang memuat flocking), lalu flocking) dikerjakan mengikuti pakem ARPU mengukur pendapatan rata-rata per pengguna sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data flocking) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga flocking) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada flocking) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, flocking) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada flocking). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada flocking) dengan pakem battle pass menggantikan pembelian satu kali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada flocking). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil flocking) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada flocking)</li>
    <li>Pokok hubungan dasar flocking) pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah flocking), dibaca persis dalam pakem kelompok Pengembangan Game: battle pass menggantikan pembelian satu kali. Istilah penyusunnya — flocking) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada flocking). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: engine menyatukan rendering, fisika, animasi, audio, jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks flocking).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada flocking), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada flocking) yang memuat flocking): diketahui dan ditanyakan ditulis lebih dulu, pakem ARPU mengukur pendapatan rata-rata per pengguna diterapkan pada flocking) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada flocking) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada flocking), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada flocking) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian flocking) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan flocking) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian flocking) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan flocking) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem telemetri mencatat retensi, churn, dan sesi bermain dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada flocking) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (engine menyatukan rendering, fisika, animasi, audio, jaringan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan flocking) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada flocking). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil flocking) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan flocking) pada kasus nyata dalam parameter penentu dan sensitivitasnya pada flocking)</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti flocking) sebagaimana dirumuskan pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Pembaca dikenalkan pada kosakata pokoknya — flocking) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada flocking), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur flocking) diringkas oleh pakem kelompok berikut: telemetri mencatat retensi, churn, dan sesi bermain. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi flocking) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus flocking) dari awal sampai akhir: rumusan soal, penerapan pakem ARPU mengukur pendapatan rata-rata per pengguna pada flocking), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data flocking) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang flocking) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada flocking) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar flocking)") dan subbab berikutnya ("Pertanyaan terbuka terkait flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar flocking)" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem finite state machine menggerakkan keputusan NPC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil flocking) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada flocking) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada flocking). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem telemetri mencatat retensi, churn, dan sesi bermain, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada flocking). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok flocking) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait flocking) dalam parameter penentu dan sensitivitasnya pada flocking)</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; kerangka kerja terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: flocking) dipahami mengikuti pakem kelompok Pengembangan Game — engine menyatukan rendering, fisika, animasi, audio, jaringan. Unsur istilah yang menyusunnya (flocking)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada flocking) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada flocking) bertumpu pada pakem kelompok ini: telemetri mencatat retensi, churn, dan sesi bermain. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal flocking) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada flocking) diambil kasus yang memuat flocking), lalu flocking) dikerjakan mengikuti pakem ARPU mengukur pendapatan rata-rata per pengguna sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data flocking) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga flocking) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada flocking) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan flocking) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan flocking) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai flocking)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada flocking) dengan pakem battle pass menggantikan pembelian satu kali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai flocking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan flocking) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada flocking). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil flocking) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai flocking) dalam parameter penentu dan sensitivitasnya pada flocking)</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; kerangka kerja terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: flocking) dipahami mengikuti pakem kelompok Pengembangan Game — battle pass menggantikan pembelian satu kali. Istilah penyusunnya — flocking) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada flocking). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada flocking) bertumpu pada pakem kelompok ini: pengujian black box menilai AI permainan tanpa melihat kode. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal flocking) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada flocking) diambil kasus yang memuat flocking), lalu flocking) dikerjakan mengikuti pakem telemetri mencatat retensi, churn, dan sesi bermain sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data flocking) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga flocking) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada flocking). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait flocking)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait flocking)" sebagai bekal masuk; tanpa bekal itu, flocking) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada flocking) untuk dipakai pada bab berikutnya, "Keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada flocking) dengan pakem finite state machine menggerakkan keputusan NPC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian pathfinding: A, navmesh dan kedudukannya dalam bab ini; Mekanisme pathfinding: A, navmesh langkah demi langkah; Penerapan pathfinding: A, navmesh pada kasus nyata; Salah tafsir yang lazim mengenai pathfinding: A, navmesh. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pathfinding: A, navmesh dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan pathfinding: A dari navmesh dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pathfinding: A dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pathfinding: A, navmesh, dibaca persis dalam pakem kelompok Pengembangan Game: ARPU mengukur pendapatan rata-rata per pengguna. Pembaca dikenalkan pada kosakata pokoknya — pathfinding: A; navmesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: engine menyatukan rendering, fisika, animasi, audio, jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pathfinding: A, navmesh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pathfinding: A, navmesh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini yang memuat pathfinding: A: diketahui dan ditanyakan ditulis lebih dulu, pakem battle pass menggantikan pembelian satu kali diterapkan pada pathfinding: A, navmesh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pathfinding: A diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pathfinding: A, navmesh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme pathfinding: A, navmesh langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pathfinding: A, navmesh meletakkan bekal bagi seluruh rangkaian keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme pathfinding: A, navmesh langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pengujian black box menilai AI permainan tanpa melihat kode dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme pathfinding: A, navmesh langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pathfinding: A tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pathfinding: A dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini</li>
    <li>Pokok navmesh langkah demi langkah pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pathfinding: A, navmesh dipahami mengikuti pakem kelompok Pengembangan Game — battle pass menggantikan pembelian satu kali. Istilah penyusunnya — pathfinding: A; navmesh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pathfinding: A, navmesh bertumpu pada pakem kelompok ini: engine menyatukan rendering, fisika, animasi, audio, jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pathfinding: A, navmesh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini diambil kasus yang memuat pathfinding: A, lalu pathfinding: A, navmesh dikerjakan mengikuti pakem finite state machine menggerakkan keputusan NPC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pathfinding: A dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pathfinding: A, navmesh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian pathfinding: A, navmesh dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan pathfinding: A, navmesh pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pathfinding: A, navmesh dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan pathfinding: A, navmesh pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini dengan pakem pengujian black box menilai AI permainan tanpa melihat kode; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pathfinding: A, navmesh, kekeliruan khas pembaca adalah tertukar antara pathfinding: A dan navmesh, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan pathfinding: A, navmesh pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan pathfinding: A dari navmesh dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pathfinding: A dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini</li>
    <li>Pokok navmesh pada kasus nyata pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; dimensi hitung terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pathfinding: A, navmesh dipahami mengikuti pakem kelompok Pengembangan Game — battle pass menggantikan pembelian satu kali. Pembaca dikenalkan pada kosakata pokoknya — pathfinding: A; navmesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pathfinding: A, navmesh bertumpu pada pakem kelompok ini: engine menyatukan rendering, fisika, animasi, audio, jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pathfinding: A, navmesh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini diambil kasus yang memuat pathfinding: A, lalu pathfinding: A, navmesh dikerjakan mengikuti pakem finite state machine menggerakkan keputusan NPC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pathfinding: A dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pathfinding: A, navmesh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme pathfinding: A, navmesh langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme pathfinding: A, navmesh langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai pathfinding: A, navmesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini dengan pakem ARPU mengukur pendapatan rata-rata per pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pathfinding: A, navmesh, kekeliruan khas pembaca adalah tertukar antara pathfinding: A dan navmesh, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai pathfinding: A, navmesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pathfinding: A — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pathfinding: A dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; kerangka kerja terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pathfinding: A, navmesh, dibaca persis dalam pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Istilah penyusunnya — pathfinding: A; navmesh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengujian black box menilai AI permainan tanpa melihat kode. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pathfinding: A, navmesh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pathfinding: A, navmesh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini yang memuat pathfinding: A: diketahui dan ditanyakan ditulis lebih dulu, pakem ARPU mengukur pendapatan rata-rata per pengguna diterapkan pada pathfinding: A, navmesh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pathfinding: A diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pathfinding: A, navmesh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan pathfinding: A, navmesh pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pathfinding: A, navmesh pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang pathfinding: A, navmesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem finite state machine menggerakkan keputusan NPC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pathfinding: A, navmesh ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pengujian black box menilai AI permainan tanpa melihat kode); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang pathfinding: A, navmesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pathfinding: A — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pathfinding: A dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; kerangka kerja terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pathfinding: A, navmesh, dibaca persis dalam pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Istilah penyusunnya — pathfinding: A; navmesh — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pathfinding: A, navmesh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pathfinding: A, navmesh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini yang memuat pathfinding: A: diketahui dan ditanyakan ditulis lebih dulu, pakem ARPU mengukur pendapatan rata-rata per pengguna diterapkan pada pathfinding: A, navmesh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pathfinding: A diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pathfinding: A, navmesh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pathfinding: A, navmesh") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai pathfinding: A, navmesh" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pathfinding: A, navmesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem engine menyatukan rendering, fisika, animasi, audio, jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan pathfinding: A, navmesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pathfinding: A — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pathfinding: A dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pathfinding: A, navmesh dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (pathfinding: A; navmesh) diurai lebih dulu, sebab kekeliruan pada keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pathfinding: A, navmesh bertumpu pada pakem kelompok ini: ARPU mengukur pendapatan rata-rata per pengguna. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pathfinding: A, navmesh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini diambil kasus yang memuat pathfinding: A, lalu pathfinding: A, navmesh dikerjakan mengikuti pakem pengujian black box menilai AI permainan tanpa melihat kode sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pathfinding: A dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pathfinding: A, navmesh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang pathfinding: A, navmesh" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi (NPC cerdas)". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan keterkaitan pathfinding: A, navmesh dengan bahasan lain di buku ini dengan pakem battle pass menggantikan pembelian satu kali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pathfinding: A, navmesh, kekeliruan khas pembaca adalah tertukar antara pathfinding: A dan navmesh, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Batas keabsahan uraian tentang aplikasi (NPC cerdas)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (NPC cerdas); Penerapan aplikasi (NPC cerdas) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (NPC cerdas); Pertanyaan terbuka terkait aplikasi (NPC cerdas). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi (NPC cerdas) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (NPC cerdas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (NPC cerdas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi (NPC cerdas)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (NPC cerdas) pada subbab ini</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (NPC cerdas) sebagaimana dirumuskan pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (aplikasi (NPC cerdas)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (NPC cerdas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (NPC cerdas) diringkas oleh pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (NPC cerdas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (NPC cerdas) dari awal sampai akhir: rumusan soal, penerapan pakem pengujian black box menilai AI permainan tanpa melihat kode pada aplikasi (NPC cerdas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (NPC cerdas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (NPC cerdas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (NPC cerdas) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi (NPC cerdas) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (NPC cerdas) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi (NPC cerdas). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (NPC cerdas) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem battle pass menggantikan pembelian satu kali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (NPC cerdas) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (NPC cerdas) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (NPC cerdas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (NPC cerdas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (NPC cerdas) pada kasus nyata dalam batas keabsahan uraian tentang aplikasi (NPC cerdas)</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; kerangka kerja terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (NPC cerdas) sebagaimana dirumuskan pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (NPC cerdas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (NPC cerdas), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (NPC cerdas) diringkas oleh pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (NPC cerdas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (NPC cerdas) dari awal sampai akhir: rumusan soal, penerapan pakem battle pass menggantikan pembelian satu kali pada aplikasi (NPC cerdas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (NPC cerdas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (NPC cerdas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (NPC cerdas) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pengujian black box menilai AI permainan tanpa melihat kode; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (NPC cerdas) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (NPC cerdas) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi (NPC cerdas). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ARPU mengukur pendapatan rata-rata per pengguna, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (NPC cerdas). Pada akhir subbab, pembaca sanggup membedakan aplikasi (NPC cerdas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi (NPC cerdas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi (NPC cerdas)</li>
    <li>Pokok kegagalan model aplikasi (NPC cerdas) pada subbab ini</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (NPC cerdas) sebagaimana dirumuskan pakem kelompok Pengembangan Game: battle pass menggantikan pembelian satu kali. Istilah penyusunnya — aplikasi (NPC cerdas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi (NPC cerdas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (NPC cerdas) diringkas oleh pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (NPC cerdas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (NPC cerdas) dari awal sampai akhir: rumusan soal, penerapan pakem finite state machine menggerakkan keputusan NPC pada aplikasi (NPC cerdas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (NPC cerdas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (NPC cerdas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (NPC cerdas). Ruang subbab sebelumnya ("Penerapan aplikasi (NPC cerdas) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (NPC cerdas) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem pengujian black box menilai AI permainan tanpa melihat kode; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (NPC cerdas) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (NPC cerdas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (NPC cerdas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (NPC cerdas) dalam batas keabsahan uraian tentang aplikasi (NPC cerdas)</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (NPC cerdas), dibaca persis dalam pakem kelompok Pengembangan Game: ARPU mengukur pendapatan rata-rata per pengguna. Istilah penyusunnya — aplikasi (NPC cerdas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi (NPC cerdas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: telemetri mencatat retensi, churn, dan sesi bermain. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (NPC cerdas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (NPC cerdas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (NPC cerdas) yang memuat aplikasi (NPC cerdas): diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada aplikasi (NPC cerdas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (NPC cerdas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (NPC cerdas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (NPC cerdas). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (NPC cerdas)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem engine menyatukan rendering, fisika, animasi, audio, jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (NPC cerdas). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (NPC cerdas) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (NPC cerdas) dalam batas keabsahan uraian tentang aplikasi (NPC cerdas)</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; kerangka kerja terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (NPC cerdas) dipahami mengikuti pakem kelompok Pengembangan Game — battle pass menggantikan pembelian satu kali. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (NPC cerdas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (NPC cerdas), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (NPC cerdas) bertumpu pada pakem kelompok ini: ARPU mengukur pendapatan rata-rata per pengguna. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (NPC cerdas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi (NPC cerdas) diambil kasus yang memuat aplikasi (NPC cerdas), lalu aplikasi (NPC cerdas) dikerjakan mengikuti pakem finite state machine menggerakkan keputusan NPC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (NPC cerdas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (NPC cerdas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (NPC cerdas). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (NPC cerdas)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi (NPC cerdas) dengan pakem telemetri mencatat retensi, churn, dan sesi bermain; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (NPC cerdas). Pada akhir subbab, pembaca sanggup membedakan aplikasi (NPC cerdas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi (NPC cerdas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (NPC cerdas) dalam batas keabsahan uraian tentang aplikasi (NPC cerdas)</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; kerangka kerja terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (NPC cerdas), dibaca persis dalam pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Istilah penyusunnya — aplikasi (NPC cerdas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi (NPC cerdas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (NPC cerdas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (NPC cerdas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (NPC cerdas) yang memuat aplikasi (NPC cerdas): diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada aplikasi (NPC cerdas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (NPC cerdas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (NPC cerdas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (NPC cerdas). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi (NPC cerdas) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem ARPU mengukur pendapatan rata-rata per pengguna dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree; Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata; Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Pada akhir subbab, pembaca sanggup membedakan game AI (NPC: state machine dari behavior tree dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian game AI (NPC: state machine dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — game AI (NPC: state machine; behavior tree — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: battle pass menggantikan pembelian satu kali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem engine menyatukan rendering, fisika, animasi, audio, jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, game AI (NPC: state machine, behavior tree meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree dengan pakem pengujian black box menilai AI permainan tanpa melihat kode; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil game AI (NPC: state machine dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree</li>
    <li>Pokok hubungan dasar game AI (NPC: state machine pada subbab ini</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — game AI (NPC: state machine; behavior tree — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem engine menyatukan rendering, fisika, animasi, audio, jaringan diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem telemetri mencatat retensi, churn, dan sesi bermain dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada game AI (NPC: state machine, behavior tree ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (battle pass menggantikan pembelian satu kali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok game AI (NPC: state machine tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan game AI (NPC: state machine dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada kasus nyata pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — game AI (NPC: state machine; behavior tree — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengujian black box menilai AI permainan tanpa melihat kode. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem ARPU mengukur pendapatan rata-rata per pengguna diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree") dan subbab berikutnya ("Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem telemetri mencatat retensi, churn, dan sesi bermain dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada game AI (NPC: state machine, behavior tree ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pengujian black box menilai AI permainan tanpa melihat kode); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai game AI (NPC: state machine — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait game AI (NPC: state machine dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (game AI (NPC: state machine; behavior tree) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: engine menyatukan rendering, fisika, animasi, audio, jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem pengujian black box menilai AI permainan tanpa melihat kode sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree dengan pakem ARPU mengukur pendapatan rata-rata per pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil game AI (NPC: state machine dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam game AI (NPC: state machine dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti game AI (NPC: state machine, behavior tree sebagaimana dirumuskan pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — game AI (NPC: state machine; behavior tree — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur game AI (NPC: state machine, behavior tree diringkas oleh pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi game AI (NPC: state machine, behavior tree pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus game AI (NPC: state machine dari awal sampai akhir: rumusan soal, penerapan pakem telemetri mencatat retensi, churn, dan sesi bermain pada game AI (NPC: state machine, behavior tree, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data game AI (NPC: state machine yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang game AI (NPC: state machine, behavior tree dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree") dan subbab berikutnya ("Sintesis sementara mengenai game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem ARPU mengukur pendapatan rata-rata per pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil game AI (NPC: state machine, behavior tree sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai game AI (NPC: state machine — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai game AI (NPC: state machine dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — game AI (NPC: state machine; behavior tree — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: engine menyatukan rendering, fisika, animasi, audio, jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem pengujian black box menilai AI permainan tanpa melihat kode sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree untuk dipakai pada bab berikutnya, "Teknik analisis terkait game AI (NPC: state machine, behavior tree". Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami game AI (NPC: state machine, behavior tree dengan pakem battle pass menggantikan pembelian satu kali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Teknik analisis terkait game AI (NPC: state machine, behavior tree</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree; Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah; Batas keabsahan dan kegagalan model game AI (NPC: state machine, behavior tree. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait game AI (NPC: state machine, behavior tree sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian teknik analisis terkait game AI (NPC: state machine, behavior tree. Pada akhir subbab, pembaca sanggup membedakan game AI (NPC: state machine dari behavior tree dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait game AI (NPC: state machine, behavior tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian game AI (NPC: state machine dalam teknik analisis terkait game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — game AI (NPC: state machine; behavior tree — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait game AI (NPC: state machine, behavior tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: pengujian black box menilai AI permainan tanpa melihat kode. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait game AI (NPC: state machine, behavior tree diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem telemetri mencatat retensi, churn, dan sesi bermain sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait game AI (NPC: state machine, behavior tree dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, game AI (NPC: state machine, behavior tree meletakkan bekal bagi seluruh rangkaian teknik analisis terkait game AI (NPC: state machine, behavior tree. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait game AI (NPC: state machine, behavior tree dengan pakem battle pass menggantikan pembelian satu kali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian teknik analisis terkait game AI (NPC: state machine, behavior tree. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil game AI (NPC: state machine dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait game AI (NPC: state machine, behavior tree</li>
    <li>Pokok hubungan dasar game AI (NPC: state machine pada subbab ini</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; kerangka kerja terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — game AI (NPC: state machine; behavior tree — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait game AI (NPC: state machine, behavior tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: engine menyatukan rendering, fisika, animasi, audio, jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait game AI (NPC: state machine, behavior tree diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem ARPU mengukur pendapatan rata-rata per pengguna sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian game AI (NPC: state machine, behavior tree dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan teknik analisis terkait game AI (NPC: state machine, behavior tree dengan pakem pengujian black box menilai AI permainan tanpa melihat kode; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada game AI (NPC: state machine, behavior tree, kekeliruan khas pembaca adalah tertukar antara game AI (NPC: state machine dan behavior tree, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian teknik analisis terkait game AI (NPC: state machine, behavior tree. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil game AI (NPC: state machine dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme game AI (NPC: state machine dalam teknik analisis terkait game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti game AI (NPC: state machine, behavior tree sebagaimana dirumuskan pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — game AI (NPC: state machine; behavior tree — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait game AI (NPC: state machine, behavior tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur game AI (NPC: state machine, behavior tree diringkas oleh pakem kelompok berikut: pengujian black box menilai AI permainan tanpa melihat kode. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi game AI (NPC: state machine, behavior tree pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus game AI (NPC: state machine dari awal sampai akhir: rumusan soal, penerapan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan pada game AI (NPC: state machine, behavior tree, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data game AI (NPC: state machine yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang game AI (NPC: state machine, behavior tree dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree") dan subbab berikutnya ("Batas keabsahan dan kegagalan model game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem battle pass menggantikan pembelian satu kali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil game AI (NPC: state machine, behavior tree sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada game AI (NPC: state machine, behavior tree rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait game AI (NPC: state machine, behavior tree. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengujian black box menilai AI permainan tanpa melihat kode, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian teknik analisis terkait game AI (NPC: state machine, behavior tree. Pada akhir subbab, pembaca sanggup membedakan game AI (NPC: state machine dari behavior tree dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait game AI (NPC: state machine, behavior tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait game AI (NPC: state machine, behavior tree</li>
    <li>Pokok kegagalan model game AI (NPC: state machine pada subbab ini</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — game AI (NPC: state machine; behavior tree — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait game AI (NPC: state machine, behavior tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait game AI (NPC: state machine, behavior tree yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem telemetri mencatat retensi, churn, dan sesi bermain dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian teknik analisis terkait game AI (NPC: state machine, behavior tree. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil game AI (NPC: state machine dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang game AI (NPC: state machine dalam teknik analisis terkait game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (game AI (NPC: state machine; behavior tree) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait game AI (NPC: state machine, behavior tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait game AI (NPC: state machine, behavior tree yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem telemetri mencatat retensi, churn, dan sesi bermain diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model game AI (NPC: state machine, behavior tree") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem engine menyatukan rendering, fisika, animasi, audio, jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian teknik analisis terkait game AI (NPC: state machine, behavior tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai game AI (NPC: state machine — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan game AI (NPC: state machine dalam teknik analisis terkait game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; dimensi hitung terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — game AI (NPC: state machine; behavior tree — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait game AI (NPC: state machine, behavior tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait game AI (NPC: state machine, behavior tree yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem telemetri mencatat retensi, churn, dan sesi bermain diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait game AI (NPC: state machine, behavior tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree") dan subbab berikutnya ("Sintesis sementara mengenai game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem battle pass menggantikan pembelian satu kali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada game AI (NPC: state machine, behavior tree ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ARPU mengukur pendapatan rata-rata per pengguna); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian teknik analisis terkait game AI (NPC: state machine, behavior tree. Pada akhir subbab, pembaca sanggup membedakan game AI (NPC: state machine dari behavior tree dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait game AI (NPC: state machine, behavior tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai game AI (NPC: state machine dalam teknik analisis terkait game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — game AI (NPC: state machine; behavior tree — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait game AI (NPC: state machine, behavior tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: telemetri mencatat retensi, churn, dan sesi bermain. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait game AI (NPC: state machine, behavior tree yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem battle pass menggantikan pembelian satu kali diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait game AI (NPC: state machine, behavior tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait game AI (NPC: state machine, behavior tree untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan pathfinding: A, navmesh". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem ARPU mengukur pendapatan rata-rata per pengguna dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Contoh penerapan gagasan pathfinding: A, navmesh</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian pathfinding: A, navmesh dan kedudukannya dalam bab ini; Penerapan pathfinding: A, navmesh pada kasus nyata; Pertanyaan terbuka terkait pathfinding: A, navmesh; Teknik pengukuran yang terkait dengan pathfinding: A, navmesh. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan pathfinding: A, navmesh sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pathfinding: A, navmesh dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian contoh penerapan gagasan pathfinding: A, navmesh. Pada akhir subbab, pembaca sanggup membedakan pathfinding: A dari navmesh dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan pathfinding: A, navmesh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pathfinding: A dalam contoh penerapan gagasan pathfinding: A, navmesh</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; dimensi hitung terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pathfinding: A, navmesh, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — pathfinding: A; navmesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan pathfinding: A, navmesh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: engine menyatukan rendering, fisika, animasi, audio, jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pathfinding: A, navmesh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pathfinding: A, navmesh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan pathfinding: A, navmesh yang memuat pathfinding: A: diketahui dan ditanyakan ditulis lebih dulu, pakem telemetri mencatat retensi, churn, dan sesi bermain diterapkan pada pathfinding: A, navmesh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pathfinding: A diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pathfinding: A, navmesh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan pathfinding: A, navmesh. Ruang subbab berikutnya ("Penerapan pathfinding: A, navmesh pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pathfinding: A, navmesh meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan pathfinding: A, navmesh. Ke depan, hasilnya diteruskan ke "Penerapan pathfinding: A, navmesh pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pengujian black box menilai AI permainan tanpa melihat kode dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan pathfinding: A, navmesh pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian contoh penerapan gagasan pathfinding: A, navmesh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pathfinding: A — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pathfinding: A dalam contoh penerapan gagasan pathfinding: A, navmesh</li>
    <li>Pokok navmesh pada kasus nyata pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; kerangka kerja terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pathfinding: A, navmesh dipahami mengikuti pakem kelompok Pengembangan Game — battle pass menggantikan pembelian satu kali. Unsur istilah yang menyusunnya (pathfinding: A; navmesh) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan pathfinding: A, navmesh umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pathfinding: A, navmesh bertumpu pada pakem kelompok ini: pengujian black box menilai AI permainan tanpa melihat kode. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pathfinding: A, navmesh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan pathfinding: A, navmesh diambil kasus yang memuat pathfinding: A, lalu pathfinding: A, navmesh dikerjakan mengikuti pakem engine menyatukan rendering, fisika, animasi, audio, jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pathfinding: A dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pathfinding: A, navmesh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan pathfinding: A, navmesh dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian pathfinding: A, navmesh dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian pathfinding: A, navmesh dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait pathfinding: A, navmesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan pathfinding: A, navmesh dengan pakem finite state machine menggerakkan keputusan NPC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pathfinding: A, navmesh, kekeliruan khas pembaca adalah tertukar antara pathfinding: A dan navmesh, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait pathfinding: A, navmesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian contoh penerapan gagasan pathfinding: A, navmesh. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pathfinding: A tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pathfinding: A dalam contoh penerapan gagasan pathfinding: A, navmesh</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pathfinding: A, navmesh dipahami mengikuti pakem kelompok Pengembangan Game — engine menyatukan rendering, fisika, animasi, audio, jaringan. Pembaca dikenalkan pada kosakata pokoknya — pathfinding: A; navmesh — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan pathfinding: A, navmesh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pathfinding: A, navmesh bertumpu pada pakem kelompok ini: finite state machine menggerakkan keputusan NPC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pathfinding: A, navmesh dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan pathfinding: A, navmesh diambil kasus yang memuat pathfinding: A, lalu pathfinding: A, navmesh dikerjakan mengikuti pakem pengujian black box menilai AI permainan tanpa melihat kode sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pathfinding: A dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pathfinding: A, navmesh harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan pathfinding: A, navmesh. Ruang subbab sebelumnya ("Penerapan pathfinding: A, navmesh pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan pathfinding: A, navmesh pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan pathfinding: A, navmesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan pathfinding: A, navmesh dengan pakem ARPU mengukur pendapatan rata-rata per pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan pathfinding: A, navmesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian contoh penerapan gagasan pathfinding: A, navmesh. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pathfinding: A dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pathfinding: A dalam contoh penerapan gagasan pathfinding: A, navmesh</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pathfinding: A, navmesh, dibaca persis dalam pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Unsur istilah yang menyusunnya (pathfinding: A; navmesh) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan pathfinding: A, navmesh umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengujian black box menilai AI permainan tanpa melihat kode. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pathfinding: A, navmesh.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pathfinding: A, navmesh, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan pathfinding: A, navmesh yang memuat pathfinding: A: diketahui dan ditanyakan ditulis lebih dulu, pakem ARPU mengukur pendapatan rata-rata per pengguna diterapkan pada pathfinding: A, navmesh baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pathfinding: A diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pathfinding: A, navmesh, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan pathfinding: A, navmesh dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pathfinding: A, navmesh") dan subbab berikutnya ("Sintesis sementara mengenai pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait pathfinding: A, navmesh" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai pathfinding: A, navmesh", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem battle pass menggantikan pembelian satu kali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pathfinding: A, navmesh ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pengujian black box menilai AI permainan tanpa melihat kode); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai pathfinding: A, navmesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pathfinding: A, navmesh secara tepat dalam rangkaian contoh penerapan gagasan pathfinding: A, navmesh. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pathfinding: A dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pathfinding: A dalam contoh penerapan gagasan pathfinding: A, navmesh</li>
    <li>Pokok navmesh pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; kerangka kerja terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pathfinding: A, navmesh sebagaimana dirumuskan pakem kelompok Pengembangan Game: ARPU mengukur pendapatan rata-rata per pengguna. Unsur istilah yang menyusunnya (pathfinding: A; navmesh) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan pathfinding: A, navmesh umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pathfinding: A, navmesh diringkas oleh pakem kelompok berikut: engine menyatukan rendering, fisika, animasi, audio, jaringan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pathfinding: A, navmesh pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pathfinding: A dari awal sampai akhir: rumusan soal, penerapan pakem pengujian black box menilai AI permainan tanpa melihat kode pada pathfinding: A, navmesh, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pathfinding: A yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pathfinding: A, navmesh dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan pathfinding: A, navmesh. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pathfinding: A, navmesh") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan pathfinding: A, navmesh" sebagai bekal masuk; tanpa bekal itu, pathfinding: A, navmesh kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan pathfinding: A, navmesh untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada movement: steering behavior". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem telemetri mencatat retensi, churn, dan sesi bermain; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pathfinding: A, navmesh sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Parameter penentu dan sensitivitasnya pada movement: steering behavior</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui bukti, data, dan contoh pendukung movement: steering behavior; Penerapan movement: steering behavior pada kasus nyata; Pertanyaan terbuka terkait movement: steering behavior; Sejarah singkat pemahaman tentang movement: steering behavior. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada movement: steering behavior sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung movement: steering behavior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan movement: steering behavior secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada movement: steering behavior. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil movement: steering behavior dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada movement: steering behavior</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung movement: steering behavior pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: movement: steering behavior dipahami mengikuti pakem kelompok Pengembangan Game — engine menyatukan rendering, fisika, animasi, audio, jaringan. Pembaca dikenalkan pada kosakata pokoknya — movement: steering behavior — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada movement: steering behavior, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada movement: steering behavior bertumpu pada pakem kelompok ini: telemetri mencatat retensi, churn, dan sesi bermain. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal movement: steering behavior dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada movement: steering behavior diambil kasus yang memuat movement: steering behavior, lalu movement: steering behavior dikerjakan mengikuti pakem finite state machine menggerakkan keputusan NPC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data movement: steering behavior dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga movement: steering behavior harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada movement: steering behavior. Ruang subbab berikutnya ("Penerapan movement: steering behavior pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, movement: steering behavior meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada movement: steering behavior. Ke depan, hasilnya diteruskan ke "Penerapan movement: steering behavior pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada movement: steering behavior dengan pakem ARPU mengukur pendapatan rata-rata per pengguna; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan movement: steering behavior pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan movement: steering behavior secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada movement: steering behavior. Pada akhir subbab, pembaca sanggup membedakan movement: steering behavior dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada movement: steering behavior.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan movement: steering behavior pada kasus nyata dalam parameter penentu dan sensitivitasnya pada movement: steering behavior</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; kerangka kerja terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti movement: steering behavior sebagaimana dirumuskan pakem kelompok Pengembangan Game: engine menyatukan rendering, fisika, animasi, audio, jaringan. Istilah penyusunnya — movement: steering behavior — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada movement: steering behavior. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur movement: steering behavior diringkas oleh pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi movement: steering behavior pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus movement: steering behavior dari awal sampai akhir: rumusan soal, penerapan pakem pengujian black box menilai AI permainan tanpa melihat kode pada movement: steering behavior, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data movement: steering behavior yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang movement: steering behavior dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada movement: steering behavior. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung movement: steering behavior") dan subbab berikutnya ("Pertanyaan terbuka terkait movement: steering behavior") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung movement: steering behavior" sebagai bekal masuk; tanpa bekal itu, movement: steering behavior kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait movement: steering behavior", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem ARPU mengukur pendapatan rata-rata per pengguna; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil movement: steering behavior sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada movement: steering behavior rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada movement: steering behavior. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem finite state machine menggerakkan keputusan NPC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait movement: steering behavior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan movement: steering behavior secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada movement: steering behavior. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok movement: steering behavior tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait movement: steering behavior dalam parameter penentu dan sensitivitasnya pada movement: steering behavior</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; kerangka kerja terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: movement: steering behavior dipahami mengikuti pakem kelompok Pengembangan Game — battle pass menggantikan pembelian satu kali. Pembaca dikenalkan pada kosakata pokoknya — movement: steering behavior — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada movement: steering behavior, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada movement: steering behavior bertumpu pada pakem kelompok ini: finite state machine menggerakkan keputusan NPC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal movement: steering behavior dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada movement: steering behavior diambil kasus yang memuat movement: steering behavior, lalu movement: steering behavior dikerjakan mengikuti pakem telemetri mencatat retensi, churn, dan sesi bermain sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data movement: steering behavior dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga movement: steering behavior harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada movement: steering behavior dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan movement: steering behavior pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang movement: steering behavior") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan movement: steering behavior pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, movement: steering behavior kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang movement: steering behavior", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada movement: steering behavior dengan pakem pengujian black box menilai AI permainan tanpa melihat kode; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang movement: steering behavior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan movement: steering behavior secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada movement: steering behavior. Pada akhir subbab, pembaca sanggup membedakan movement: steering behavior dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada movement: steering behavior.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang movement: steering behavior dalam parameter penentu dan sensitivitasnya pada movement: steering behavior</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah movement: steering behavior, dibaca persis dalam pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Pembaca dikenalkan pada kosakata pokoknya — movement: steering behavior — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada movement: steering behavior, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks movement: steering behavior.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada movement: steering behavior, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada movement: steering behavior yang memuat movement: steering behavior: diketahui dan ditanyakan ditulis lebih dulu, pakem battle pass menggantikan pembelian satu kali diterapkan pada movement: steering behavior baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada movement: steering behavior diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada movement: steering behavior, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada movement: steering behavior dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait movement: steering behavior") dan subbab berikutnya ("Sintesis sementara mengenai movement: steering behavior") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait movement: steering behavior" sebagai bekal masuk; tanpa bekal itu, movement: steering behavior kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai movement: steering behavior", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pengujian black box menilai AI permainan tanpa melihat kode dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai movement: steering behavior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan movement: steering behavior secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada movement: steering behavior. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai movement: steering behavior — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai movement: steering behavior dalam parameter penentu dan sensitivitasnya pada movement: steering behavior</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; dimensi hitung terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah movement: steering behavior, dibaca persis dalam pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Unsur istilah yang menyusunnya (movement: steering behavior) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada movement: steering behavior umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: finite state machine menggerakkan keputusan NPC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks movement: steering behavior.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada movement: steering behavior, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada movement: steering behavior yang memuat movement: steering behavior: diketahui dan ditanyakan ditulis lebih dulu, pakem ARPU mengukur pendapatan rata-rata per pengguna diterapkan pada movement: steering behavior baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada movement: steering behavior diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada movement: steering behavior, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada movement: steering behavior. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang movement: steering behavior") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang movement: steering behavior" sebagai bekal masuk; tanpa bekal itu, movement: steering behavior kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada movement: steering behavior untuk dipakai pada bab berikutnya, "Keterkaitan movement: steering behavior dengan bahasan lain di buku ini". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem battle pass menggantikan pembelian satu kali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Keterkaitan movement: steering behavior dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui bukti, data, dan contoh pendukung movement: steering behavior; Batas keabsahan dan kegagalan model movement: steering behavior; Pertanyaan terbuka terkait movement: steering behavior; Sejarah singkat pemahaman tentang movement: steering behavior. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan movement: steering behavior dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung movement: steering behavior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan movement: steering behavior secara tepat dalam rangkaian keterkaitan movement: steering behavior dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan movement: steering behavior dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan movement: steering behavior dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan movement: steering behavior dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung movement: steering behavior pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti movement: steering behavior sebagaimana dirumuskan pakem kelompok Pengembangan Game: ARPU mengukur pendapatan rata-rata per pengguna. Unsur istilah yang menyusunnya (movement: steering behavior) diurai lebih dulu, sebab kekeliruan pada keterkaitan movement: steering behavior dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur movement: steering behavior diringkas oleh pakem kelompok berikut: pengujian black box menilai AI permainan tanpa melihat kode. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi movement: steering behavior pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus movement: steering behavior dari awal sampai akhir: rumusan soal, penerapan pakem telemetri mencatat retensi, churn, dan sesi bermain pada movement: steering behavior, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data movement: steering behavior yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang movement: steering behavior dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan movement: steering behavior dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model movement: steering behavior") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, movement: steering behavior meletakkan bekal bagi seluruh rangkaian keterkaitan movement: steering behavior dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model movement: steering behavior", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem finite state machine menggerakkan keputusan NPC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil movement: steering behavior sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model movement: steering behavior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan movement: steering behavior secara tepat dalam rangkaian keterkaitan movement: steering behavior dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok movement: steering behavior tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan movement: steering behavior dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model movement: steering behavior pada subbab ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; kerangka kerja terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah movement: steering behavior, dibaca persis dalam pakem kelompok Pengembangan Game: battle pass menggantikan pembelian satu kali. Unsur istilah yang menyusunnya (movement: steering behavior) diurai lebih dulu, sebab kekeliruan pada keterkaitan movement: steering behavior dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks movement: steering behavior.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada movement: steering behavior, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan movement: steering behavior dengan bahasan lain di buku ini yang memuat movement: steering behavior: diketahui dan ditanyakan ditulis lebih dulu, pakem engine menyatukan rendering, fisika, animasi, audio, jaringan diterapkan pada movement: steering behavior baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada movement: steering behavior diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada movement: steering behavior, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan movement: steering behavior dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung movement: steering behavior") dan subbab berikutnya ("Pertanyaan terbuka terkait movement: steering behavior") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung movement: steering behavior" sebagai bekal masuk; tanpa bekal itu, movement: steering behavior kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait movement: steering behavior", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pengujian black box menilai AI permainan tanpa melihat kode dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait movement: steering behavior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan movement: steering behavior secara tepat dalam rangkaian keterkaitan movement: steering behavior dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai movement: steering behavior — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait movement: steering behavior dalam keterkaitan movement: steering behavior dengan bahasan lain di buku ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti movement: steering behavior sebagaimana dirumuskan pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — movement: steering behavior — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan movement: steering behavior dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur movement: steering behavior diringkas oleh pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi movement: steering behavior pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus movement: steering behavior dari awal sampai akhir: rumusan soal, penerapan pakem ARPU mengukur pendapatan rata-rata per pengguna pada movement: steering behavior, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data movement: steering behavior yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang movement: steering behavior dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan movement: steering behavior dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model movement: steering behavior") dan subbab berikutnya ("Sejarah singkat pemahaman tentang movement: steering behavior") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model movement: steering behavior" sebagai bekal masuk; tanpa bekal itu, movement: steering behavior kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang movement: steering behavior", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem telemetri mencatat retensi, churn, dan sesi bermain; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil movement: steering behavior sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang movement: steering behavior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan movement: steering behavior secara tepat dalam rangkaian keterkaitan movement: steering behavior dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan movement: steering behavior dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan movement: steering behavior dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang movement: steering behavior dalam keterkaitan movement: steering behavior dengan bahasan lain di buku ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti movement: steering behavior sebagaimana dirumuskan pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Pembaca dikenalkan pada kosakata pokoknya — movement: steering behavior — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan movement: steering behavior dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur movement: steering behavior diringkas oleh pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi movement: steering behavior pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus movement: steering behavior dari awal sampai akhir: rumusan soal, penerapan pakem finite state machine menggerakkan keputusan NPC pada movement: steering behavior, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data movement: steering behavior yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang movement: steering behavior dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan movement: steering behavior dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait movement: steering behavior") dan subbab berikutnya ("Sintesis sementara mengenai movement: steering behavior") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait movement: steering behavior" sebagai bekal masuk; tanpa bekal itu, movement: steering behavior kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai movement: steering behavior", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem telemetri mencatat retensi, churn, dan sesi bermain; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil movement: steering behavior sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai movement: steering behavior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan movement: steering behavior secara tepat dalam rangkaian keterkaitan movement: steering behavior dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan movement: steering behavior dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan movement: steering behavior dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai movement: steering behavior dalam keterkaitan movement: steering behavior dengan bahasan lain di buku ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah movement: steering behavior, dibaca persis dalam pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Pembaca dikenalkan pada kosakata pokoknya — movement: steering behavior — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan movement: steering behavior dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: engine menyatukan rendering, fisika, animasi, audio, jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks movement: steering behavior.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada movement: steering behavior, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan movement: steering behavior dengan bahasan lain di buku ini yang memuat movement: steering behavior: diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada movement: steering behavior baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada movement: steering behavior diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada movement: steering behavior, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan movement: steering behavior dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang movement: steering behavior") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang movement: steering behavior" sebagai bekal masuk; tanpa bekal itu, movement: steering behavior kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan movement: steering behavior dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Mekanisme di balik aplikasi (NPC cerdas)". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem ARPU mengukur pendapatan rata-rata per pengguna dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Mekanisme di balik aplikasi (NPC cerdas)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui mekanisme aplikasi (NPC cerdas) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (NPC cerdas); Salah tafsir yang lazim mengenai aplikasi (NPC cerdas); Perbandingan dengan pendekatan lain dalam aplikasi (NPC cerdas). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aplikasi (NPC cerdas) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (NPC cerdas) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian mekanisme di balik aplikasi (NPC cerdas). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (NPC cerdas) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (NPC cerdas) langkah demi langkah dalam mekanisme di balik aplikasi (NPC cerdas)</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; dimensi hitung terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (NPC cerdas) dipahami mengikuti pakem kelompok Pengembangan Game — telemetri mencatat retensi, churn, dan sesi bermain. Unsur istilah yang menyusunnya (aplikasi (NPC cerdas)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi (NPC cerdas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (NPC cerdas) bertumpu pada pakem kelompok ini: pengujian black box menilai AI permainan tanpa melihat kode. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (NPC cerdas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi (NPC cerdas) diambil kasus yang memuat aplikasi (NPC cerdas), lalu aplikasi (NPC cerdas) dikerjakan mengikuti pakem ARPU mengukur pendapatan rata-rata per pengguna sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (NPC cerdas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (NPC cerdas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (NPC cerdas). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (NPC cerdas) meletakkan bekal bagi seluruh rangkaian mekanisme di balik aplikasi (NPC cerdas). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi (NPC cerdas) dengan pakem finite state machine menggerakkan keputusan NPC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (NPC cerdas), kekeliruan khas pembaca adalah tertukar antara aplikasi (NPC cerdas) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian mekanisme di balik aplikasi (NPC cerdas). Pada akhir subbab, pembaca sanggup membedakan aplikasi (NPC cerdas) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi (NPC cerdas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik aplikasi (NPC cerdas)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (NPC cerdas) pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (NPC cerdas) dipahami mengikuti pakem kelompok Pengembangan Game — engine menyatukan rendering, fisika, animasi, audio, jaringan. Unsur istilah yang menyusunnya (aplikasi (NPC cerdas)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi (NPC cerdas) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (NPC cerdas) bertumpu pada pakem kelompok ini: finite state machine menggerakkan keputusan NPC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (NPC cerdas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi (NPC cerdas) diambil kasus yang memuat aplikasi (NPC cerdas), lalu aplikasi (NPC cerdas) dikerjakan mengikuti pakem ARPU mengukur pendapatan rata-rata per pengguna sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (NPC cerdas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (NPC cerdas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (NPC cerdas). Ruang subbab sebelumnya ("Mekanisme aplikasi (NPC cerdas) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (NPC cerdas) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi (NPC cerdas) dengan pakem pengujian black box menilai AI permainan tanpa melihat kode; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian mekanisme di balik aplikasi (NPC cerdas). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (NPC cerdas) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (NPC cerdas) dalam mekanisme di balik aplikasi (NPC cerdas)</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; kerangka kerja terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (NPC cerdas) dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (NPC cerdas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi (NPC cerdas), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (NPC cerdas) bertumpu pada pakem kelompok ini: pengujian black box menilai AI permainan tanpa melihat kode. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (NPC cerdas) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi (NPC cerdas) diambil kasus yang memuat aplikasi (NPC cerdas), lalu aplikasi (NPC cerdas) dikerjakan mengikuti pakem telemetri mencatat retensi, churn, dan sesi bermain sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (NPC cerdas) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (NPC cerdas) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi (NPC cerdas) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi (NPC cerdas) dengan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (NPC cerdas), kekeliruan khas pembaca adalah tertukar antara aplikasi (NPC cerdas) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian mekanisme di balik aplikasi (NPC cerdas). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (NPC cerdas) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (NPC cerdas) dalam mekanisme di balik aplikasi (NPC cerdas)</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; dimensi hitung terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (NPC cerdas), dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — aplikasi (NPC cerdas) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi (NPC cerdas). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (NPC cerdas).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (NPC cerdas), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi (NPC cerdas) yang memuat aplikasi (NPC cerdas): diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada aplikasi (NPC cerdas) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (NPC cerdas) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (NPC cerdas), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (NPC cerdas). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (NPC cerdas)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (NPC cerdas)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem engine menyatukan rendering, fisika, animasi, audio, jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (NPC cerdas)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (NPC cerdas) secara tepat dalam rangkaian mekanisme di balik aplikasi (NPC cerdas). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (NPC cerdas) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (NPC cerdas) dalam mekanisme di balik aplikasi (NPC cerdas)</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; kerangka kerja terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (NPC cerdas) sebagaimana dirumuskan pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (NPC cerdas) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi (NPC cerdas), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (NPC cerdas) diringkas oleh pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (NPC cerdas) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (NPC cerdas) dari awal sampai akhir: rumusan soal, penerapan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan pada aplikasi (NPC cerdas), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (NPC cerdas) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (NPC cerdas) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (NPC cerdas). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (NPC cerdas)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (NPC cerdas)" sebagai bekal masuk; tanpa bekal itu, aplikasi (NPC cerdas) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aplikasi (NPC cerdas) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree". Kedudukan subbab ini pada cabang Grafika, Antarmuka, dan Multimedia ditopang oleh pakem battle pass menggantikan pembelian satu kali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (NPC cerdas) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah; Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata; Salah tafsir yang lazim mengenai game AI (NPC: state machine, behavior tree; Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai game AI (NPC: state machine — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme game AI (NPC: state machine dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree langkah demi langkah pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; kerangka kerja terkait: battle pass menggantikan pembelian satu kali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (game AI (NPC: state machine; behavior tree) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem engine menyatukan rendering, fisika, animasi, audio, jaringan diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Ruang subbab berikutnya ("Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, game AI (NPC: state machine, behavior tree meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Ke depan, hasilnya diteruskan ke "Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem telemetri mencatat retensi, churn, dan sesi bermain dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada game AI (NPC: state machine, behavior tree ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ARPU mengukur pendapatan rata-rata per pengguna); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Pada akhir subbab, pembaca sanggup membedakan game AI (NPC: state machine dari behavior tree dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan game AI (NPC: state machine dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ARPU mengukur pendapatan rata-rata per pengguna; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — game AI (NPC: state machine; behavior tree — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme game AI (NPC: state machine, behavior tree langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem engine menyatukan rendering, fisika, animasi, audio, jaringan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada game AI (NPC: state machine, behavior tree ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ARPU mengukur pendapatan rata-rata per pengguna); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Pada akhir subbab, pembaca sanggup membedakan game AI (NPC: state machine dari behavior tree dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai game AI (NPC: state machine dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; kerangka kerja terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (game AI (NPC: state machine; behavior tree) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: battle pass menggantikan pembelian satu kali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem ARPU mengukur pendapatan rata-rata per pengguna sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan game AI (NPC: state machine, behavior tree pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree dengan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada game AI (NPC: state machine, behavior tree, kekeliruan khas pembaca adalah tertukar antara game AI (NPC: state machine dan behavior tree, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok game AI (NPC: state machine tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang game AI (NPC: state machine dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; dimensi hitung terkait: pengujian black box menilai AI permainan tanpa melihat kode</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Pembaca dikenalkan pada kosakata pokoknya — game AI (NPC: state machine; behavior tree — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: engine menyatukan rendering, fisika, animasi, audio, jaringan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem pengujian black box menilai AI permainan tanpa melihat kode sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai game AI (NPC: state machine, behavior tree") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree dengan pakem telemetri mencatat retensi, churn, dan sesi bermain; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai game AI (NPC: state machine — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan game AI (NPC: state machine dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: pengujian black box menilai AI permainan tanpa melihat kode; dimensi hitung terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: game AI (NPC: state machine, behavior tree dipahami mengikuti pakem kelompok Pengembangan Game — finite state machine menggerakkan keputusan NPC. Istilah penyusunnya — game AI (NPC: state machine; behavior tree — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada game AI (NPC: state machine, behavior tree bertumpu pada pakem kelompok ini: battle pass menggantikan pembelian satu kali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal game AI (NPC: state machine, behavior tree dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree diambil kasus yang memuat game AI (NPC: state machine, lalu game AI (NPC: state machine, behavior tree dikerjakan mengikuti pakem ARPU mengukur pendapatan rata-rata per pengguna sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data game AI (NPC: state machine dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga game AI (NPC: state machine, behavior tree harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree") dan subbab berikutnya ("Sintesis sementara mengenai game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai game AI (NPC: state machine, behavior tree", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree dengan pakem engine menyatukan rendering, fisika, animasi, audio, jaringan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada game AI (NPC: state machine, behavior tree, kekeliruan khas pembaca adalah tertukar antara game AI (NPC: state machine dan behavior tree, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai game AI (NPC: state machine, behavior tree</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan game AI (NPC: state machine, behavior tree secara tepat dalam rangkaian besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai game AI (NPC: state machine — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai game AI (NPC: state machine dalam besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree</li>
    <li>Pokok behavior tree pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: engine menyatukan rendering, fisika, animasi, audio, jaringan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah game AI (NPC: state machine, behavior tree, dibaca persis dalam pakem kelompok Pengembangan Game: finite state machine menggerakkan keputusan NPC. Unsur istilah yang menyusunnya (game AI (NPC: state machine; behavior tree) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: telemetri mencatat retensi, churn, dan sesi bermain. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks game AI (NPC: state machine, behavior tree.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada game AI (NPC: state machine, behavior tree, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree yang memuat game AI (NPC: state machine: diketahui dan ditanyakan ditulis lebih dulu, pakem pengujian black box menilai AI permainan tanpa melihat kode diterapkan pada game AI (NPC: state machine, behavior tree baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada game AI (NPC: state machine diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada game AI (NPC: state machine, behavior tree, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan game AI (NPC: state machine, behavior tree") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan game AI (NPC: state machine, behavior tree" sebagai bekal masuk; tanpa bekal itu, game AI (NPC: state machine, behavior tree kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada game AI (NPC: state machine, behavior tree untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree". Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem ARPU mengukur pendapatan rata-rata per pengguna dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Game AI: NPC, Pathfinding, dan Behavior Tree" (Bidang Ilmu Komputer, cabang Grafika, Antarmuka, dan Multimedia, kelompok Pengembangan Game). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: engine menyatukan rendering, fisika, animasi, audio, jaringan; kerangka kerja terkait: finite state machine menggerakkan keputusan NPC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pengembangan Game: telemetri mencatat retensi, churn, dan sesi bermain. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ARPU mengukur pendapatan rata-rata per pengguna. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem battle pass menggantikan pembelian satu kali diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem pengujian black box menilai AI permainan tanpa melihat kode dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; kerangka kerja terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: battle pass menggantikan pembelian satu kali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem telemetri mencatat retensi, churn, dan sesi bermain diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem finite state machine menggerakkan keputusan NPC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (battle pass menggantikan pembelian satu kali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: finite state machine menggerakkan keputusan NPC; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Pengembangan Game — battle pass menggantikan pembelian satu kali. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: pengujian black box menilai AI permainan tanpa melihat kode. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem engine menyatukan rendering, fisika, animasi, audio, jaringan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Grafika, Antarmuka, dan Multimedia, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree dengan pakem finite state machine menggerakkan keputusan NPC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: telemetri mencatat retensi, churn, dan sesi bermain; dimensi hitung terkait: ARPU mengukur pendapatan rata-rata per pengguna</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pengembangan Game: pengujian black box menilai AI permainan tanpa melihat kode. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: engine menyatukan rendering, fisika, animasi, audio, jaringan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem finite state machine menggerakkan keputusan NPC diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem battle pass menggantikan pembelian satu kali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: battle pass menggantikan pembelian satu kali; dimensi hitung terkait: telemetri mencatat retensi, churn, dan sesi bermain</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Pengembangan Game: ARPU mengukur pendapatan rata-rata per pengguna. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengujian black box menilai AI permainan tanpa melihat kode. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem battle pass menggantikan pembelian satu kali diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: game AI: NPC, Pathfinding, dan Behavior Tree. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Pengembangan Game. Pada peta cabang Grafika, Antarmuka, dan Multimedia, pokok ini bertumpu pada pakem finite state machine menggerakkan keputusan NPC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
