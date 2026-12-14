<h1>Sistem yang Andal: Reliability Block Diagram dan Fault Tree</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Diagram blok keandalan (RBD): seri, paralel, k-out-of-n, redundancy dan diversity; fault tree analysis (FTA): top event, gerbang AND/OR, basic events, minimal cut sets; event tree sekilas; kapan RBD dan kapan FTA; perhitungan R(t) sistem dari komponen. TIDAK membahas FTA sebagai metode RCA investigasi insiden (milik Buku 12 (Rekayasa Terapan dan Keandalan)), tidak membahas desain redundansi perangkat keselamatan SIL/PL (milik rumpun PLC, SCADA, dan Otomasi Pabrik di Kontrol Mekatronika dan Robotika), dan tidak membahas perancangan sirkuit keandalan elektronik (milik bidang 04 KELISTRIKAN)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem availability = MTBF / (MTBF + MTTR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dengan pakem kurva bak mandi: awal, acak, aus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kurva bak mandi: awal, acak, aus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem Weibull: R(t) = exp(-(t/eta)^beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dengan pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; dimensi hitung terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Weibull: R(t) = exp(-(t/eta)^beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem kurva bak mandi: awal, acak, aus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dengan pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem availability = MTBF / (MTBF + MTTR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dengan pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem kurva bak mandi: awal, acak, aus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dengan pakem Weibull: R(t) = exp(-(t/eta)^beta); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva bak mandi: awal, acak, aus diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree untuk dipakai pada bab berikutnya, "Teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem Weibull: R(t) = exp(-(t/eta)^beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n; Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah; Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Pada akhir subbab, pembaca sanggup membedakan diagram blok keandalan (RBD): seri dari paralel dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian diagram blok keandalan (RBD): seri dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagram blok keandalan (RBD): seri, paralel, k-out-of-n dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n diambil kasus yang memuat diagram blok keandalan (RBD): seri, lalu diagram blok keandalan (RBD): seri, paralel, k-out-of-n dikerjakan mengikuti pakem availability = MTBF / (MTBF + MTTR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagram blok keandalan (RBD): seri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagram blok keandalan (RBD): seri, paralel, k-out-of-n harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, diagram blok keandalan (RBD): seri, paralel, k-out-of-n meletakkan bekal bagi seluruh rangkaian teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan pakem kurva bak mandi: awal, acak, aus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagram blok keandalan (RBD): seri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok hubungan dasar diagram blok keandalan (RBD): seri pada subbab ini</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagram blok keandalan (RBD): seri, paralel, k-out-of-n dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (diagram blok keandalan (RBD): seri; paralel; k-out-of-n) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n diambil kasus yang memuat diagram blok keandalan (RBD): seri, lalu diagram blok keandalan (RBD): seri, paralel, k-out-of-n dikerjakan mengikuti pakem MTBF = eta x Gamma(1 + 1/beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagram blok keandalan (RBD): seri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagram blok keandalan (RBD): seri, paralel, k-out-of-n harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan pakem availability = MTBF / (MTBF + MTTR); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, kekeliruan khas pembaca adalah tertukar antara diagram blok keandalan (RBD): seri dan paralel, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagram blok keandalan (RBD): seri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme diagram blok keandalan (RBD): seri dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n langkah demi langkah pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagram blok keandalan (RBD): seri, paralel, k-out-of-n dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (diagram blok keandalan (RBD): seri; paralel; k-out-of-n) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n diambil kasus yang memuat diagram blok keandalan (RBD): seri, lalu diagram blok keandalan (RBD): seri, paralel, k-out-of-n dikerjakan mengikuti pakem kurva bak mandi: awal, acak, aus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagram blok keandalan (RBD): seri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagram blok keandalan (RBD): seri, paralel, k-out-of-n harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan pakem MTBF = eta x Gamma(1 + 1/beta); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, kekeliruan khas pembaca adalah tertukar antara diagram blok keandalan (RBD): seri dan paralel, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagram blok keandalan (RBD): seri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan diagram blok keandalan (RBD): seri dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada kasus nyata pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagram blok keandalan (RBD): seri, paralel, k-out-of-n diringkas oleh pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagram blok keandalan (RBD): seri dari awal sampai akhir: rumusan soal, penerapan pakem Weibull: R(t) = exp(-(t/eta)^beta) pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagram blok keandalan (RBD): seri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagram blok keandalan (RBD): seri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok kegagalan model diagram blok keandalan (RBD): seri pada subbab ini</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagram blok keandalan (RBD): seri, paralel, k-out-of-n dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (diagram blok keandalan (RBD): seri; paralel; k-out-of-n) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n diambil kasus yang memuat diagram blok keandalan (RBD): seri, lalu diagram blok keandalan (RBD): seri, paralel, k-out-of-n dikerjakan mengikuti pakem kurva bak mandi: awal, acak, aus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagram blok keandalan (RBD): seri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagram blok keandalan (RBD): seri, paralel, k-out-of-n harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan pakem MTBF = eta x Gamma(1 + 1/beta); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagram blok keandalan (RBD): seri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang diagram blok keandalan (RBD): seri dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagram blok keandalan (RBD): seri, paralel, k-out-of-n dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n diambil kasus yang memuat diagram blok keandalan (RBD): seri, lalu diagram blok keandalan (RBD): seri, paralel, k-out-of-n dikerjakan mengikuti pakem availability = MTBF / (MTBF + MTTR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagram blok keandalan (RBD): seri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagram blok keandalan (RBD): seri, paralel, k-out-of-n harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan pakem kurva bak mandi: awal, acak, aus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Pada akhir subbab, pembaca sanggup membedakan diagram blok keandalan (RBD): seri dari paralel dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagram blok keandalan (RBD): seri, paralel, k-out-of-n diringkas oleh pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagram blok keandalan (RBD): seri dari awal sampai akhir: rumusan soal, penerapan pakem MTBF = eta x Gamma(1 + 1/beta) pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagram blok keandalan (RBD): seri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA". Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva bak mandi: awal, acak, aus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui mekanisme kapan RBD dan kapan FTA langkah demi langkah; Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA; Pertanyaan terbuka terkait kapan RBD dan kapan FTA; Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme kapan RBD dan kapan FTA langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan RBD dan kapan FTA secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Pada akhir subbab, pembaca sanggup membedakan kapan RBD dari kapan FTA dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kapan RBD dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan RBD dan kapan FTA sebagaimana dirumuskan pakem kelompok Teknik Keandalan: availability = MTBF / (MTBF + MTTR). Pembaca dikenalkan pada kosakata pokoknya — kapan RBD; kapan FTA — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan RBD dan kapan FTA diringkas oleh pakem kelompok berikut: redundansi paralel menaikkan keandalan sistem. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan RBD dan kapan FTA pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan RBD dari awal sampai akhir: rumusan soal, penerapan pakem Weibull: R(t) = exp(-(t/eta)^beta) pada kapan RBD dan kapan FTA, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan RBD yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan RBD dan kapan FTA dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kapan RBD dan kapan FTA meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva bak mandi: awal, acak, aus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan RBD dan kapan FTA sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kapan RBD dan kapan FTA rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem redundansi paralel menaikkan keandalan sistem, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan RBD dan kapan FTA secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kapan RBD dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA</li>
    <li>Pokok kegagalan model kapan RBD pada subbab ini</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan RBD dan kapan FTA dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — kapan RBD; kapan FTA — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan RBD dan kapan FTA bertumpu pada pakem kelompok ini: availability = MTBF / (MTBF + MTTR). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan RBD dan kapan FTA dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA diambil kasus yang memuat kapan RBD, lalu kapan RBD dan kapan FTA dikerjakan mengikuti pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan RBD dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan RBD dan kapan FTA harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Mekanisme kapan RBD dan kapan FTA langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kapan RBD dan kapan FTA langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kapan RBD dan kapan FTA kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kapan RBD dan kapan FTA", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA dengan pakem Weibull: R(t) = exp(-(t/eta)^beta); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan RBD dan kapan FTA secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan RBD — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kapan RBD dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan RBD dan kapan FTA sebagaimana dirumuskan pakem kelompok Teknik Keandalan: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Pembaca dikenalkan pada kosakata pokoknya — kapan RBD; kapan FTA — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan RBD dan kapan FTA diringkas oleh pakem kelompok berikut: redundansi paralel menaikkan keandalan sistem. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan RBD dan kapan FTA pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan RBD dari awal sampai akhir: rumusan soal, penerapan pakem availability = MTBF / (MTBF + MTTR) pada kapan RBD dan kapan FTA, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan RBD yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan RBD dan kapan FTA dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA" sebagai bekal masuk; tanpa bekal itu, kapan RBD dan kapan FTA kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan RBD dan kapan FTA sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan RBD dan kapan FTA secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kapan RBD dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kapan RBD dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan RBD dan kapan FTA dipahami mengikuti pakem kelompok Teknik Keandalan — Weibull: R(t) = exp(-(t/eta)^beta). Unsur istilah yang menyusunnya (kapan RBD; kapan FTA) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan RBD dan kapan FTA bertumpu pada pakem kelompok ini: MTBF = eta x Gamma(1 + 1/beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan RBD dan kapan FTA dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA diambil kasus yang memuat kapan RBD, lalu kapan RBD dan kapan FTA dikerjakan mengikuti pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan RBD dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan RBD dan kapan FTA harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kapan RBD dan kapan FTA") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kapan RBD dan kapan FTA" sebagai bekal masuk; tanpa bekal itu, kapan RBD dan kapan FTA kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kapan RBD dan kapan FTA", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA dengan pakem availability = MTBF / (MTBF + MTTR); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan RBD dan kapan FTA secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Pada akhir subbab, pembaca sanggup membedakan kapan RBD dari kapan FTA dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kapan RBD dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan RBD dan kapan FTA dipahami mengikuti pakem kelompok Teknik Keandalan — availability = MTBF / (MTBF + MTTR). Istilah penyusunnya — kapan RBD; kapan FTA — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan RBD dan kapan FTA bertumpu pada pakem kelompok ini: redundansi paralel menaikkan keandalan sistem. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan RBD dan kapan FTA dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA diambil kasus yang memuat kapan RBD, lalu kapan RBD dan kapan FTA dikerjakan mengikuti pakem MTBF = eta x Gamma(1 + 1/beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan RBD dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan RBD dan kapan FTA harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA" sebagai bekal masuk; tanpa bekal itu, kapan RBD dan kapan FTA kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA untuk dipakai pada bab berikutnya, "Keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA dengan pakem kurva bak mandi: awal, acak, aus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kapan RBD dan kapan FTA, kekeliruan khas pembaca adalah tertukar antara kapan RBD dan kapan FTA, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui besaran penentu dan hubungan dasar perhitungan R(t) sistem dari komponen; Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen; Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen; Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai perhitungan R(t) sistem dari komponen — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perhitungan R(t) sistem dari komponen dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (perhitungan R(t) sistem dari komponen) diurai lebih dulu, sebab kekeliruan pada keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perhitungan R(t) sistem dari komponen bertumpu pada pakem kelompok ini: MTBF = eta x Gamma(1 + 1/beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perhitungan R(t) sistem dari komponen dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini diambil kasus yang memuat perhitungan R(t) sistem dari komponen, lalu perhitungan R(t) sistem dari komponen dikerjakan mengikuti pakem availability = MTBF / (MTBF + MTTR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perhitungan R(t) sistem dari komponen dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perhitungan R(t) sistem dari komponen harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, perhitungan R(t) sistem dari komponen meletakkan bekal bagi seluruh rangkaian keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini dengan pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perhitungan R(t) sistem dari komponen, kekeliruan khas pembaca adalah tertukar antara perhitungan R(t) sistem dari komponen dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perhitungan R(t) sistem dari komponen tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perhitungan R(t) sistem dari komponen sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (perhitungan R(t) sistem dari komponen) diurai lebih dulu, sebab kekeliruan pada keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perhitungan R(t) sistem dari komponen diringkas oleh pakem kelompok berikut: availability = MTBF / (MTBF + MTTR). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perhitungan R(t) sistem dari komponen pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perhitungan R(t) sistem dari komponen dari awal sampai akhir: rumusan soal, penerapan pakem MTBF = eta x Gamma(1 + 1/beta) pada perhitungan R(t) sistem dari komponen, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perhitungan R(t) sistem dari komponen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perhitungan R(t) sistem dari komponen dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perhitungan R(t) sistem dari komponen sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada perhitungan R(t) sistem dari komponen rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem availability = MTBF / (MTBF + MTTR), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan perhitungan R(t) sistem dari komponen dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: Weibull: R(t) = exp(-(t/eta)^beta); kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perhitungan R(t) sistem dari komponen sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — perhitungan R(t) sistem dari komponen — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perhitungan R(t) sistem dari komponen diringkas oleh pakem kelompok berikut: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perhitungan R(t) sistem dari komponen pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perhitungan R(t) sistem dari komponen dari awal sampai akhir: rumusan soal, penerapan pakem Weibull: R(t) = exp(-(t/eta)^beta) pada perhitungan R(t) sistem dari komponen, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perhitungan R(t) sistem dari komponen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perhitungan R(t) sistem dari komponen dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem MTBF = eta x Gamma(1 + 1/beta); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perhitungan R(t) sistem dari komponen sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada perhitungan R(t) sistem dari komponen rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perhitungan R(t) sistem dari komponen tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perhitungan R(t) sistem dari komponen sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — perhitungan R(t) sistem dari komponen — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perhitungan R(t) sistem dari komponen diringkas oleh pakem kelompok berikut: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perhitungan R(t) sistem dari komponen pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perhitungan R(t) sistem dari komponen dari awal sampai akhir: rumusan soal, penerapan pakem MTBF = eta x Gamma(1 + 1/beta) pada perhitungan R(t) sistem dari komponen, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perhitungan R(t) sistem dari komponen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perhitungan R(t) sistem dari komponen dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem availability = MTBF / (MTBF + MTTR); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perhitungan R(t) sistem dari komponen sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada perhitungan R(t) sistem dari komponen rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perhitungan R(t) sistem dari komponen tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perhitungan R(t) sistem dari komponen dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — perhitungan R(t) sistem dari komponen — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perhitungan R(t) sistem dari komponen bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perhitungan R(t) sistem dari komponen dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini diambil kasus yang memuat perhitungan R(t) sistem dari komponen, lalu perhitungan R(t) sistem dari komponen dikerjakan mengikuti pakem MTBF = eta x Gamma(1 + 1/beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perhitungan R(t) sistem dari komponen dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perhitungan R(t) sistem dari komponen harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Sintesis sementara mengenai perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini dengan pakem Weibull: R(t) = exp(-(t/eta)^beta); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perhitungan R(t) sistem dari komponen, kekeliruan khas pembaca adalah tertukar antara perhitungan R(t) sistem dari komponen dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perhitungan R(t) sistem dari komponen tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perhitungan R(t) sistem dari komponen dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah perhitungan R(t) sistem dari komponen, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (perhitungan R(t) sistem dari komponen) diurai lebih dulu, sebab kekeliruan pada keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Weibull: R(t) = exp(-(t/eta)^beta). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks perhitungan R(t) sistem dari komponen.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada perhitungan R(t) sistem dari komponen, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini yang memuat perhitungan R(t) sistem dari komponen: diketahui dan ditanyakan ditulis lebih dulu, pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan diterapkan pada perhitungan R(t) sistem dari komponen baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada perhitungan R(t) sistem dari komponen diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada perhitungan R(t) sistem dari komponen, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Fault tree analysis (FTA): top event, gerbang AND/OR, basic". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem availability = MTBF / (MTBF + MTTR) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada perhitungan R(t) sistem dari komponen ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Weibull: R(t) = exp(-(t/eta)^beta)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Fault tree analysis (FTA): top event, gerbang AND/OR, basic</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung fault tree analysis (FTA): top event, gerbang AND/OR, basic; Penerapan fault tree analysis (FTA): top event, gerbang AND/OR, basic pada kasus nyata; Pertanyaan terbuka terkait fault tree analysis (FTA): top event, gerbang AND/OR, basic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan fault tree analysis (FTA): top event, gerbang AND/OR, basic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fault tree analysis (FTA): top event, gerbang AND/OR, basic secara tepat dalam rangkaian fault tree analysis (FTA): top event, gerbang AND/OR, basic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fault tree analysis (FTA): top event dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fault tree analysis (FTA): top event dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fault tree analysis (FTA): top event, gerbang AND/OR, basic, dibaca persis dalam pakem kelompok Teknik Keandalan: MTBF = eta x Gamma(1 + 1/beta). Unsur istilah yang menyusunnya (fault tree analysis (FTA): top event; gerbang AND/OR; basic) diurai lebih dulu, sebab kekeliruan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fault tree analysis (FTA): top event, gerbang AND/OR, basic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fault tree analysis (FTA): top event, gerbang AND/OR, basic yang memuat fault tree analysis (FTA): top event: diketahui dan ditanyakan ditulis lebih dulu, pakem availability = MTBF / (MTBF + MTTR) diterapkan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fault tree analysis (FTA): top event diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fault tree analysis (FTA): top event, gerbang AND/OR, basic meletakkan bekal bagi seluruh rangkaian fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung fault tree analysis (FTA): top event, gerbang AND/OR, basic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem Weibull: R(t) = exp(-(t/eta)^beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fault tree analysis (FTA): top event, gerbang AND/OR, basic secara tepat dalam rangkaian fault tree analysis (FTA): top event, gerbang AND/OR, basic. Pada akhir subbab, pembaca sanggup membedakan fault tree analysis (FTA): top event dari gerbang AND/OR dan memilih pendekatan yang tepat untuk masing-masing di dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung fault tree analysis (FTA): top event pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fault tree analysis (FTA): top event, gerbang AND/OR, basic, dibaca persis dalam pakem kelompok Teknik Keandalan: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Unsur istilah yang menyusunnya (fault tree analysis (FTA): top event; gerbang AND/OR; basic) diurai lebih dulu, sebab kekeliruan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MTBF = eta x Gamma(1 + 1/beta). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fault tree analysis (FTA): top event, gerbang AND/OR, basic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fault tree analysis (FTA): top event, gerbang AND/OR, basic yang memuat fault tree analysis (FTA): top event: diketahui dan ditanyakan ditulis lebih dulu, pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu diterapkan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fault tree analysis (FTA): top event diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab sebelumnya ("Pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan fault tree analysis (FTA): top event, gerbang AND/OR, basic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fault tree analysis (FTA): top event, gerbang AND/OR, basic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan fault tree analysis (FTA): top event, gerbang AND/OR, basic pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem redundansi paralel menaikkan keandalan sistem dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan fault tree analysis (FTA): top event, gerbang AND/OR, basic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fault tree analysis (FTA): top event, gerbang AND/OR, basic secara tepat dalam rangkaian fault tree analysis (FTA): top event, gerbang AND/OR, basic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fault tree analysis (FTA): top event — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fault tree analysis (FTA): top event dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada kasus nyata pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fault tree analysis (FTA): top event, gerbang AND/OR, basic, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — fault tree analysis (FTA): top event; gerbang AND/OR; basic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fault tree analysis (FTA): top event, gerbang AND/OR, basic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang fault tree analysis (FTA): top event, gerbang AND/OR, basic yang memuat fault tree analysis (FTA): top event: diketahui dan ditanyakan ditulis lebih dulu, pakem MTBF = eta x Gamma(1 + 1/beta) diterapkan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fault tree analysis (FTA): top event diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung fault tree analysis (FTA): top event, gerbang AND/OR, basic") dan subbab berikutnya ("Pertanyaan terbuka terkait fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung fault tree analysis (FTA): top event, gerbang AND/OR, basic" sebagai bekal masuk; tanpa bekal itu, fault tree analysis (FTA): top event, gerbang AND/OR, basic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait fault tree analysis (FTA): top event, gerbang AND/OR, basic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva bak mandi: awal, acak, aus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada fault tree analysis (FTA): top event, gerbang AND/OR, basic ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fault tree analysis (FTA): top event, gerbang AND/OR, basic secara tepat dalam rangkaian fault tree analysis (FTA): top event, gerbang AND/OR, basic. Pada akhir subbab, pembaca sanggup membedakan fault tree analysis (FTA): top event dari gerbang AND/OR dan memilih pendekatan yang tepat untuk masing-masing di dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fault tree analysis (FTA): top event dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fault tree analysis (FTA): top event, gerbang AND/OR, basic sebagaimana dirumuskan pakem kelompok Teknik Keandalan: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Istilah penyusunnya — fault tree analysis (FTA): top event; gerbang AND/OR; basic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fault tree analysis (FTA): top event, gerbang AND/OR, basic diringkas oleh pakem kelompok berikut: redundansi paralel menaikkan keandalan sistem. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fault tree analysis (FTA): top event, gerbang AND/OR, basic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fault tree analysis (FTA): top event dari awal sampai akhir: rumusan soal, penerapan pakem Weibull: R(t) = exp(-(t/eta)^beta) pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fault tree analysis (FTA): top event yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fault tree analysis (FTA): top event, gerbang AND/OR, basic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fault tree analysis (FTA): top event, gerbang AND/OR, basic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan fault tree analysis (FTA): top event, gerbang AND/OR, basic pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan fault tree analysis (FTA): top event, gerbang AND/OR, basic pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, fault tree analysis (FTA): top event, gerbang AND/OR, basic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang fault tree analysis (FTA): top event, gerbang AND/OR, basic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem MTBF = eta x Gamma(1 + 1/beta); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fault tree analysis (FTA): top event, gerbang AND/OR, basic sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fault tree analysis (FTA): top event, gerbang AND/OR, basic secara tepat dalam rangkaian fault tree analysis (FTA): top event, gerbang AND/OR, basic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fault tree analysis (FTA): top event — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fault tree analysis (FTA): top event dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fault tree analysis (FTA): top event, gerbang AND/OR, basic sebagaimana dirumuskan pakem kelompok Teknik Keandalan: MTBF = eta x Gamma(1 + 1/beta). Istilah penyusunnya — fault tree analysis (FTA): top event; gerbang AND/OR; basic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fault tree analysis (FTA): top event, gerbang AND/OR, basic diringkas oleh pakem kelompok berikut: availability = MTBF / (MTBF + MTTR). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fault tree analysis (FTA): top event, gerbang AND/OR, basic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fault tree analysis (FTA): top event dari awal sampai akhir: rumusan soal, penerapan pakem redundansi paralel menaikkan keandalan sistem pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fault tree analysis (FTA): top event yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fault tree analysis (FTA): top event, gerbang AND/OR, basic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini fault tree analysis (FTA): top event, gerbang AND/OR, basic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait fault tree analysis (FTA): top event, gerbang AND/OR, basic" sebagai bekal masuk; tanpa bekal itu, fault tree analysis (FTA): top event, gerbang AND/OR, basic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal fault tree analysis (FTA): top event, gerbang AND/OR, basic untuk dipakai pada bab berikutnya, "Teknik analisis terkait perhitungan R(t) sistem dari komponen". Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fault tree analysis (FTA): top event, gerbang AND/OR, basic sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teknik analisis terkait perhitungan R(t) sistem dari komponen</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian perhitungan R(t) sistem dari komponen dan kedudukannya dalam bab ini; Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah; Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen; Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait perhitungan R(t) sistem dari komponen sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perhitungan R(t) sistem dari komponen dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian teknik analisis terkait perhitungan R(t) sistem dari komponen. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perhitungan R(t) sistem dari komponen tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perhitungan R(t) sistem dari komponen dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah perhitungan R(t) sistem dari komponen, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (perhitungan R(t) sistem dari komponen) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait perhitungan R(t) sistem dari komponen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: availability = MTBF / (MTBF + MTTR). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks perhitungan R(t) sistem dari komponen.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada perhitungan R(t) sistem dari komponen, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait perhitungan R(t) sistem dari komponen yang memuat perhitungan R(t) sistem dari komponen: diketahui dan ditanyakan ditulis lebih dulu, pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu diterapkan pada perhitungan R(t) sistem dari komponen baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada perhitungan R(t) sistem dari komponen diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada perhitungan R(t) sistem dari komponen, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait perhitungan R(t) sistem dari komponen dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, perhitungan R(t) sistem dari komponen meletakkan bekal bagi seluruh rangkaian teknik analisis terkait perhitungan R(t) sistem dari komponen. Ke depan, hasilnya diteruskan ke "Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva bak mandi: awal, acak, aus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada perhitungan R(t) sistem dari komponen ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (availability = MTBF / (MTBF + MTTR)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian teknik analisis terkait perhitungan R(t) sistem dari komponen. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil perhitungan R(t) sistem dari komponen dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perhitungan R(t) sistem dari komponen dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (perhitungan R(t) sistem dari komponen) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait perhitungan R(t) sistem dari komponen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perhitungan R(t) sistem dari komponen bertumpu pada pakem kelompok ini: MTBF = eta x Gamma(1 + 1/beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perhitungan R(t) sistem dari komponen dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait perhitungan R(t) sistem dari komponen diambil kasus yang memuat perhitungan R(t) sistem dari komponen, lalu perhitungan R(t) sistem dari komponen dikerjakan mengikuti pakem Weibull: R(t) = exp(-(t/eta)^beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perhitungan R(t) sistem dari komponen dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perhitungan R(t) sistem dari komponen harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Pengertian perhitungan R(t) sistem dari komponen dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian perhitungan R(t) sistem dari komponen dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait perhitungan R(t) sistem dari komponen dengan pakem kurva bak mandi: awal, acak, aus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perhitungan R(t) sistem dari komponen, kekeliruan khas pembaca adalah tertukar antara perhitungan R(t) sistem dari komponen dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian teknik analisis terkait perhitungan R(t) sistem dari komponen. Pada akhir subbab, pembaca sanggup membedakan perhitungan R(t) sistem dari komponen dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait perhitungan R(t) sistem dari komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Pokok kegagalan model perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perhitungan R(t) sistem dari komponen sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — perhitungan R(t) sistem dari komponen — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait perhitungan R(t) sistem dari komponen, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perhitungan R(t) sistem dari komponen diringkas oleh pakem kelompok berikut: Weibull: R(t) = exp(-(t/eta)^beta). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perhitungan R(t) sistem dari komponen pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perhitungan R(t) sistem dari komponen dari awal sampai akhir: rumusan soal, penerapan pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu pada perhitungan R(t) sistem dari komponen, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perhitungan R(t) sistem dari komponen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perhitungan R(t) sistem dari komponen dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva bak mandi: awal, acak, aus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perhitungan R(t) sistem dari komponen sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada perhitungan R(t) sistem dari komponen rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Weibull: R(t) = exp(-(t/eta)^beta), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian teknik analisis terkait perhitungan R(t) sistem dari komponen. Pada akhir subbab, pembaca sanggup membedakan perhitungan R(t) sistem dari komponen dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait perhitungan R(t) sistem dari komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah perhitungan R(t) sistem dari komponen, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — perhitungan R(t) sistem dari komponen — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks perhitungan R(t) sistem dari komponen.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada perhitungan R(t) sistem dari komponen, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait perhitungan R(t) sistem dari komponen yang memuat perhitungan R(t) sistem dari komponen: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva bak mandi: awal, acak, aus diterapkan pada perhitungan R(t) sistem dari komponen baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada perhitungan R(t) sistem dari komponen diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada perhitungan R(t) sistem dari komponen, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem MTBF = eta x Gamma(1 + 1/beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada perhitungan R(t) sistem dari komponen ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian teknik analisis terkait perhitungan R(t) sistem dari komponen. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai perhitungan R(t) sistem dari komponen — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perhitungan R(t) sistem dari komponen sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — perhitungan R(t) sistem dari komponen — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait perhitungan R(t) sistem dari komponen, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perhitungan R(t) sistem dari komponen diringkas oleh pakem kelompok berikut: Weibull: R(t) = exp(-(t/eta)^beta). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perhitungan R(t) sistem dari komponen pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perhitungan R(t) sistem dari komponen dari awal sampai akhir: rumusan soal, penerapan pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu pada perhitungan R(t) sistem dari komponen, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perhitungan R(t) sistem dari komponen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perhitungan R(t) sistem dari komponen dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait perhitungan R(t) sistem dari komponen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem availability = MTBF / (MTBF + MTTR); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perhitungan R(t) sistem dari komponen sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada perhitungan R(t) sistem dari komponen rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Weibull: R(t) = exp(-(t/eta)^beta), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian teknik analisis terkait perhitungan R(t) sistem dari komponen. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perhitungan R(t) sistem dari komponen tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perhitungan R(t) sistem dari komponen sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (perhitungan R(t) sistem dari komponen) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait perhitungan R(t) sistem dari komponen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perhitungan R(t) sistem dari komponen diringkas oleh pakem kelompok berikut: MTBF = eta x Gamma(1 + 1/beta). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perhitungan R(t) sistem dari komponen pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perhitungan R(t) sistem dari komponen dari awal sampai akhir: rumusan soal, penerapan pakem Weibull: R(t) = exp(-(t/eta)^beta) pada perhitungan R(t) sistem dari komponen, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perhitungan R(t) sistem dari komponen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perhitungan R(t) sistem dari komponen dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait perhitungan R(t) sistem dari komponen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Sintesis sementara mengenai perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perhitungan R(t) sistem dari komponen sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada perhitungan R(t) sistem dari komponen rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem MTBF = eta x Gamma(1 + 1/beta), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian teknik analisis terkait perhitungan R(t) sistem dari komponen. Pada akhir subbab, pembaca sanggup membedakan perhitungan R(t) sistem dari komponen dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait perhitungan R(t) sistem dari komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perhitungan R(t) sistem dari komponen dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: Weibull: R(t) = exp(-(t/eta)^beta); kerangka kerja terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perhitungan R(t) sistem dari komponen dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — perhitungan R(t) sistem dari komponen — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perhitungan R(t) sistem dari komponen bertumpu pada pakem kelompok ini: MTBF = eta x Gamma(1 + 1/beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perhitungan R(t) sistem dari komponen dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait perhitungan R(t) sistem dari komponen diambil kasus yang memuat perhitungan R(t) sistem dari komponen, lalu perhitungan R(t) sistem dari komponen dikerjakan mengikuti pakem availability = MTBF / (MTBF + MTTR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perhitungan R(t) sistem dari komponen dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perhitungan R(t) sistem dari komponen harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait perhitungan R(t) sistem dari komponen untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada event tree sekilas". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait perhitungan R(t) sistem dari komponen dengan pakem kurva bak mandi: awal, acak, aus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perhitungan R(t) sistem dari komponen, kekeliruan khas pembaca adalah tertukar antara perhitungan R(t) sistem dari komponen dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada event tree sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui bukti, data, dan contoh pendukung event tree sekilas; Salah tafsir yang lazim mengenai event tree sekilas; Sejarah singkat pemahaman tentang event tree sekilas; Teknik pengukuran yang terkait dengan event tree sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada event tree sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian besaran dan hubungan kunci pada event tree sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai event tree sekilas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada event tree sekilas</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung event tree sekilas pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti event tree sekilas sebagaimana dirumuskan pakem kelompok Teknik Keandalan: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Unsur istilah yang menyusunnya (event tree sekilas) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada event tree sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur event tree sekilas diringkas oleh pakem kelompok berikut: kurva bak mandi: awal, acak, aus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi event tree sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus event tree sekilas dari awal sampai akhir: rumusan soal, penerapan pakem MTBF = eta x Gamma(1 + 1/beta) pada event tree sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data event tree sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang event tree sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, event tree sekilas meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada event tree sekilas. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem redundansi paralel menaikkan keandalan sistem; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil event tree sekilas sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian besaran dan hubungan kunci pada event tree sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai event tree sekilas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai event tree sekilas dalam besaran dan hubungan kunci pada event tree sekilas</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah event tree sekilas, dibaca persis dalam pakem kelompok Teknik Keandalan: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Pembaca dikenalkan pada kosakata pokoknya — event tree sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada event tree sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MTBF = eta x Gamma(1 + 1/beta). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks event tree sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada event tree sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada event tree sekilas yang memuat event tree sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem availability = MTBF / (MTBF + MTTR) diterapkan pada event tree sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada event tree sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada event tree sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada event tree sekilas. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung event tree sekilas") dan subbab berikutnya ("Sejarah singkat pemahaman tentang event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem redundansi paralel menaikkan keandalan sistem dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada event tree sekilas ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (MTBF = eta x Gamma(1 + 1/beta)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian besaran dan hubungan kunci pada event tree sekilas. Pada akhir subbab, pembaca sanggup membedakan event tree sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada event tree sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang event tree sekilas dalam besaran dan hubungan kunci pada event tree sekilas</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah event tree sekilas, dibaca persis dalam pakem kelompok Teknik Keandalan: availability = MTBF / (MTBF + MTTR). Unsur istilah yang menyusunnya (event tree sekilas) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada event tree sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: redundansi paralel menaikkan keandalan sistem. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks event tree sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada event tree sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada event tree sekilas yang memuat event tree sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem Weibull: R(t) = exp(-(t/eta)^beta) diterapkan pada event tree sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada event tree sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada event tree sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada event tree sekilas. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai event tree sekilas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian besaran dan hubungan kunci pada event tree sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil event tree sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan event tree sekilas dalam besaran dan hubungan kunci pada event tree sekilas</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti event tree sekilas sebagaimana dirumuskan pakem kelompok Teknik Keandalan: Weibull: R(t) = exp(-(t/eta)^beta). Istilah penyusunnya — event tree sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada event tree sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur event tree sekilas diringkas oleh pakem kelompok berikut: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi event tree sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus event tree sekilas dari awal sampai akhir: rumusan soal, penerapan pakem availability = MTBF / (MTBF + MTTR) pada event tree sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data event tree sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang event tree sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang event tree sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil event tree sekilas sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada event tree sekilas rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada event tree sekilas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian besaran dan hubungan kunci pada event tree sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok event tree sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam event tree sekilas dalam besaran dan hubungan kunci pada event tree sekilas</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti event tree sekilas sebagaimana dirumuskan pakem kelompok Teknik Keandalan: availability = MTBF / (MTBF + MTTR). Istilah penyusunnya — event tree sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada event tree sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur event tree sekilas diringkas oleh pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi event tree sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus event tree sekilas dari awal sampai akhir: rumusan soal, penerapan pakem MTBF = eta x Gamma(1 + 1/beta) pada event tree sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data event tree sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang event tree sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada event tree sekilas. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada event tree sekilas untuk dipakai pada bab berikutnya, "Model teoretis untuk kapan RBD dan kapan FTA". Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva bak mandi: awal, acak, aus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil event tree sekilas sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Model teoretis untuk kapan RBD dan kapan FTA</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui besaran penentu dan hubungan dasar kapan RBD dan kapan FTA; Mekanisme kapan RBD dan kapan FTA langkah demi langkah; Penerapan kapan RBD dan kapan FTA pada kasus nyata; Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk kapan RBD dan kapan FTA sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan RBD dan kapan FTA secara tepat dalam rangkaian model teoretis untuk kapan RBD dan kapan FTA. Pada akhir subbab, pembaca sanggup membedakan kapan RBD dari kapan FTA dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk kapan RBD dan kapan FTA.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok hubungan dasar kapan RBD pada subbab ini</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan RBD dan kapan FTA sebagaimana dirumuskan pakem kelompok Teknik Keandalan: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Pembaca dikenalkan pada kosakata pokoknya — kapan RBD; kapan FTA — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk kapan RBD dan kapan FTA, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan RBD dan kapan FTA diringkas oleh pakem kelompok berikut: Weibull: R(t) = exp(-(t/eta)^beta). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan RBD dan kapan FTA pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan RBD dari awal sampai akhir: rumusan soal, penerapan pakem MTBF = eta x Gamma(1 + 1/beta) pada kapan RBD dan kapan FTA, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan RBD yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan RBD dan kapan FTA dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk kapan RBD dan kapan FTA. Ruang subbab berikutnya ("Mekanisme kapan RBD dan kapan FTA langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kapan RBD dan kapan FTA meletakkan bekal bagi seluruh rangkaian model teoretis untuk kapan RBD dan kapan FTA. Ke depan, hasilnya diteruskan ke "Mekanisme kapan RBD dan kapan FTA langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan RBD dan kapan FTA sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kapan RBD dan kapan FTA rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk kapan RBD dan kapan FTA. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Weibull: R(t) = exp(-(t/eta)^beta), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme kapan RBD dan kapan FTA langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan RBD dan kapan FTA secara tepat dalam rangkaian model teoretis untuk kapan RBD dan kapan FTA. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan RBD tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kapan RBD dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA langkah demi langkah pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan RBD dan kapan FTA, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — kapan RBD; kapan FTA — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk kapan RBD dan kapan FTA, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan RBD dan kapan FTA.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan RBD dan kapan FTA, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk kapan RBD dan kapan FTA yang memuat kapan RBD: diketahui dan ditanyakan ditulis lebih dulu, pakem Weibull: R(t) = exp(-(t/eta)^beta) diterapkan pada kapan RBD dan kapan FTA baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan RBD diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan RBD dan kapan FTA, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kapan RBD dan kapan FTA") dan subbab berikutnya ("Penerapan kapan RBD dan kapan FTA pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kapan RBD dan kapan FTA" sebagai bekal masuk; tanpa bekal itu, kapan RBD dan kapan FTA kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kapan RBD dan kapan FTA pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem availability = MTBF / (MTBF + MTTR) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kapan RBD dan kapan FTA ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan kapan RBD dan kapan FTA pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan RBD dan kapan FTA secara tepat dalam rangkaian model teoretis untuk kapan RBD dan kapan FTA. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kapan RBD dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kapan RBD dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada kasus nyata pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan RBD dan kapan FTA dipahami mengikuti pakem kelompok Teknik Keandalan — Weibull: R(t) = exp(-(t/eta)^beta). Unsur istilah yang menyusunnya (kapan RBD; kapan FTA) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk kapan RBD dan kapan FTA umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan RBD dan kapan FTA bertumpu pada pakem kelompok ini: MTBF = eta x Gamma(1 + 1/beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan RBD dan kapan FTA dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk kapan RBD dan kapan FTA diambil kasus yang memuat kapan RBD, lalu kapan RBD dan kapan FTA dikerjakan mengikuti pakem kurva bak mandi: awal, acak, aus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan RBD dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan RBD dan kapan FTA harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk kapan RBD dan kapan FTA dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme kapan RBD dan kapan FTA langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kapan RBD dan kapan FTA langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kapan RBD dan kapan FTA kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk kapan RBD dan kapan FTA dengan pakem availability = MTBF / (MTBF + MTTR); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kapan RBD dan kapan FTA, kekeliruan khas pembaca adalah tertukar antara kapan RBD dan kapan FTA, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan RBD dan kapan FTA secara tepat dalam rangkaian model teoretis untuk kapan RBD dan kapan FTA. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan RBD tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok kegagalan model kapan RBD pada subbab ini</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan RBD dan kapan FTA, dibaca persis dalam pakem kelompok Teknik Keandalan: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Istilah penyusunnya — kapan RBD; kapan FTA — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk kapan RBD dan kapan FTA. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Weibull: R(t) = exp(-(t/eta)^beta). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan RBD dan kapan FTA.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan RBD dan kapan FTA, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk kapan RBD dan kapan FTA yang memuat kapan RBD: diketahui dan ditanyakan ditulis lebih dulu, pakem MTBF = eta x Gamma(1 + 1/beta) diterapkan pada kapan RBD dan kapan FTA baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan RBD diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan RBD dan kapan FTA, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Penerapan kapan RBD dan kapan FTA pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kapan RBD dan kapan FTA pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kapan RBD dan kapan FTA kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kapan RBD dan kapan FTA", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem redundansi paralel menaikkan keandalan sistem dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan RBD dan kapan FTA secara tepat dalam rangkaian model teoretis untuk kapan RBD dan kapan FTA. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan RBD tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kapan RBD dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan RBD dan kapan FTA dipahami mengikuti pakem kelompok Teknik Keandalan — availability = MTBF / (MTBF + MTTR). Istilah penyusunnya — kapan RBD; kapan FTA — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk kapan RBD dan kapan FTA. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan RBD dan kapan FTA bertumpu pada pakem kelompok ini: redundansi paralel menaikkan keandalan sistem. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan RBD dan kapan FTA dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk kapan RBD dan kapan FTA diambil kasus yang memuat kapan RBD, lalu kapan RBD dan kapan FTA dikerjakan mengikuti pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan RBD dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan RBD dan kapan FTA harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk kapan RBD dan kapan FTA dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA" sebagai bekal masuk; tanpa bekal itu, kapan RBD dan kapan FTA kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk kapan RBD dan kapan FTA dengan pakem kurva bak mandi: awal, acak, aus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan RBD dan kapan FTA secara tepat dalam rangkaian model teoretis untuk kapan RBD dan kapan FTA. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan RBD tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kapan RBD dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan RBD dan kapan FTA sebagaimana dirumuskan pakem kelompok Teknik Keandalan: MTBF = eta x Gamma(1 + 1/beta). Unsur istilah yang menyusunnya (kapan RBD; kapan FTA) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk kapan RBD dan kapan FTA umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan RBD dan kapan FTA diringkas oleh pakem kelompok berikut: kurva bak mandi: awal, acak, aus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan RBD dan kapan FTA pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan RBD dari awal sampai akhir: rumusan soal, penerapan pakem availability = MTBF / (MTBF + MTTR) pada kapan RBD dan kapan FTA, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan RBD yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan RBD dan kapan FTA dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kapan RBD dan kapan FTA") dan subbab berikutnya ("Sintesis sementara mengenai kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kapan RBD dan kapan FTA" sebagai bekal masuk; tanpa bekal itu, kapan RBD dan kapan FTA kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kapan RBD dan kapan FTA", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem Weibull: R(t) = exp(-(t/eta)^beta); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan RBD dan kapan FTA sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan RBD dan kapan FTA secara tepat dalam rangkaian model teoretis untuk kapan RBD dan kapan FTA. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan RBD tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kapan RBD dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan RBD dan kapan FTA dipahami mengikuti pakem kelompok Teknik Keandalan — MTBF = eta x Gamma(1 + 1/beta). Unsur istilah yang menyusunnya (kapan RBD; kapan FTA) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk kapan RBD dan kapan FTA umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan RBD dan kapan FTA bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan RBD dan kapan FTA dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk kapan RBD dan kapan FTA diambil kasus yang memuat kapan RBD, lalu kapan RBD dan kapan FTA dikerjakan mengikuti pakem redundansi paralel menaikkan keandalan sistem sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan RBD dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan RBD dan kapan FTA harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA" sebagai bekal masuk; tanpa bekal itu, kapan RBD dan kapan FTA kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk kapan RBD dan kapan FTA untuk dipakai pada bab berikutnya, "Bukti dan data mengenai event tree sekilas". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk kapan RBD dan kapan FTA dengan pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Bukti dan data mengenai event tree sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian event tree sekilas dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar event tree sekilas; Mekanisme event tree sekilas langkah demi langkah; Bukti, data, dan contoh pendukung event tree sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai event tree sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian event tree sekilas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian bukti dan data mengenai event tree sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai event tree sekilas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian event tree sekilas dalam bukti dan data mengenai event tree sekilas</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: event tree sekilas dipahami mengikuti pakem kelompok Teknik Keandalan — beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Unsur istilah yang menyusunnya (event tree sekilas) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai event tree sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada event tree sekilas bertumpu pada pakem kelompok ini: MTBF = eta x Gamma(1 + 1/beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal event tree sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai event tree sekilas diambil kasus yang memuat event tree sekilas, lalu event tree sekilas dikerjakan mengikuti pakem Weibull: R(t) = exp(-(t/eta)^beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data event tree sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga event tree sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai event tree sekilas. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, event tree sekilas meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai event tree sekilas. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai event tree sekilas dengan pakem kurva bak mandi: awal, acak, aus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian bukti dan data mengenai event tree sekilas. Pada akhir subbab, pembaca sanggup membedakan event tree sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai event tree sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai event tree sekilas</li>
    <li>Pokok hubungan dasar event tree sekilas pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah event tree sekilas, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (event tree sekilas) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai event tree sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Weibull: R(t) = exp(-(t/eta)^beta). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks event tree sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada event tree sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai event tree sekilas yang memuat event tree sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva bak mandi: awal, acak, aus diterapkan pada event tree sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada event tree sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada event tree sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai event tree sekilas. Ruang subbab sebelumnya ("Pengertian event tree sekilas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme event tree sekilas langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian event tree sekilas dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme event tree sekilas langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem availability = MTBF / (MTBF + MTTR) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada event tree sekilas ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Weibull: R(t) = exp(-(t/eta)^beta)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme event tree sekilas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian bukti dan data mengenai event tree sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil event tree sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme event tree sekilas langkah demi langkah dalam bukti dan data mengenai event tree sekilas</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: event tree sekilas dipahami mengikuti pakem kelompok Teknik Keandalan — Weibull: R(t) = exp(-(t/eta)^beta). Pembaca dikenalkan pada kosakata pokoknya — event tree sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai event tree sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada event tree sekilas bertumpu pada pakem kelompok ini: kurva bak mandi: awal, acak, aus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal event tree sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai event tree sekilas diambil kasus yang memuat event tree sekilas, lalu event tree sekilas dikerjakan mengikuti pakem availability = MTBF / (MTBF + MTTR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data event tree sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga event tree sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai event tree sekilas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar event tree sekilas") dan subbab berikutnya ("Bukti, data, dan contoh pendukung event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai event tree sekilas dengan pakem redundansi paralel menaikkan keandalan sistem; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada event tree sekilas, kekeliruan khas pembaca adalah tertukar antara event tree sekilas dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian bukti dan data mengenai event tree sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil event tree sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai event tree sekilas</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung event tree sekilas pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah event tree sekilas, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (event tree sekilas) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai event tree sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: availability = MTBF / (MTBF + MTTR). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks event tree sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada event tree sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai event tree sekilas yang memuat event tree sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu diterapkan pada event tree sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada event tree sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada event tree sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme event tree sekilas langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme event tree sekilas langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem Weibull: R(t) = exp(-(t/eta)^beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian bukti dan data mengenai event tree sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil event tree sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai event tree sekilas</li>
    <li>Pokok kegagalan model event tree sekilas pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: event tree sekilas dipahami mengikuti pakem kelompok Teknik Keandalan — keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Istilah penyusunnya — event tree sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai event tree sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada event tree sekilas bertumpu pada pakem kelompok ini: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal event tree sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai event tree sekilas diambil kasus yang memuat event tree sekilas, lalu event tree sekilas dikerjakan mengikuti pakem Weibull: R(t) = exp(-(t/eta)^beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data event tree sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga event tree sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung event tree sekilas") dan subbab berikutnya ("Pertanyaan terbuka terkait event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai event tree sekilas dengan pakem redundansi paralel menaikkan keandalan sistem; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian bukti dan data mengenai event tree sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai event tree sekilas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait event tree sekilas dalam bukti dan data mengenai event tree sekilas</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah event tree sekilas, dibaca persis dalam pakem kelompok Teknik Keandalan: Weibull: R(t) = exp(-(t/eta)^beta). Istilah penyusunnya — event tree sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai event tree sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks event tree sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada event tree sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai event tree sekilas yang memuat event tree sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem availability = MTBF / (MTBF + MTTR) diterapkan pada event tree sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada event tree sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada event tree sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai event tree sekilas. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model event tree sekilas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian bukti dan data mengenai event tree sekilas. Pada akhir subbab, pembaca sanggup membedakan event tree sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai event tree sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan event tree sekilas dalam bukti dan data mengenai event tree sekilas</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti event tree sekilas sebagaimana dirumuskan pakem kelompok Teknik Keandalan: kurva bak mandi: awal, acak, aus. Istilah penyusunnya — event tree sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai event tree sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur event tree sekilas diringkas oleh pakem kelompok berikut: availability = MTBF / (MTBF + MTTR). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi event tree sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus event tree sekilas dari awal sampai akhir: rumusan soal, penerapan pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu pada event tree sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data event tree sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang event tree sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai event tree sekilas. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai event tree sekilas untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar event tree sekilas". Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem MTBF = eta x Gamma(1 + 1/beta); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil event tree sekilas sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada event tree sekilas rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai event tree sekilas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem availability = MTBF / (MTBF + MTTR), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pertanyaan terbuka seputar event tree sekilas</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui besaran penentu dan hubungan dasar event tree sekilas; Mekanisme event tree sekilas langkah demi langkah; Bukti, data, dan contoh pendukung event tree sekilas; Pertanyaan terbuka terkait event tree sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar event tree sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian pertanyaan terbuka seputar event tree sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai event tree sekilas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar event tree sekilas</li>
    <li>Pokok hubungan dasar event tree sekilas pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; dimensi hitung terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: event tree sekilas dipahami mengikuti pakem kelompok Teknik Keandalan — Weibull: R(t) = exp(-(t/eta)^beta). Pembaca dikenalkan pada kosakata pokoknya — event tree sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar event tree sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada event tree sekilas bertumpu pada pakem kelompok ini: redundansi paralel menaikkan keandalan sistem. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal event tree sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar event tree sekilas diambil kasus yang memuat event tree sekilas, lalu event tree sekilas dikerjakan mengikuti pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data event tree sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga event tree sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar event tree sekilas. Ruang subbab berikutnya ("Mekanisme event tree sekilas langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, event tree sekilas meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar event tree sekilas. Ke depan, hasilnya diteruskan ke "Mekanisme event tree sekilas langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar event tree sekilas dengan pakem MTBF = eta x Gamma(1 + 1/beta); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada event tree sekilas, kekeliruan khas pembaca adalah tertukar antara event tree sekilas dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme event tree sekilas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian pertanyaan terbuka seputar event tree sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil event tree sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme event tree sekilas langkah demi langkah dalam pertanyaan terbuka seputar event tree sekilas</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: event tree sekilas dipahami mengikuti pakem kelompok Teknik Keandalan — MTBF = eta x Gamma(1 + 1/beta). Pembaca dikenalkan pada kosakata pokoknya — event tree sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar event tree sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada event tree sekilas bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal event tree sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar event tree sekilas diambil kasus yang memuat event tree sekilas, lalu event tree sekilas dikerjakan mengikuti pakem Weibull: R(t) = exp(-(t/eta)^beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data event tree sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga event tree sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar event tree sekilas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar event tree sekilas") dan subbab berikutnya ("Bukti, data, dan contoh pendukung event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar event tree sekilas dengan pakem redundansi paralel menaikkan keandalan sistem; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada event tree sekilas, kekeliruan khas pembaca adalah tertukar antara event tree sekilas dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian pertanyaan terbuka seputar event tree sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil event tree sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar event tree sekilas</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung event tree sekilas pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti event tree sekilas sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (event tree sekilas) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar event tree sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur event tree sekilas diringkas oleh pakem kelompok berikut: kurva bak mandi: awal, acak, aus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi event tree sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus event tree sekilas dari awal sampai akhir: rumusan soal, penerapan pakem Weibull: R(t) = exp(-(t/eta)^beta) pada event tree sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data event tree sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang event tree sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar event tree sekilas. Ruang subbab sebelumnya ("Mekanisme event tree sekilas langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme event tree sekilas langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil event tree sekilas sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian pertanyaan terbuka seputar event tree sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai event tree sekilas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait event tree sekilas dalam pertanyaan terbuka seputar event tree sekilas</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: event tree sekilas dipahami mengikuti pakem kelompok Teknik Keandalan — kurva bak mandi: awal, acak, aus. Istilah penyusunnya — event tree sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar event tree sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada event tree sekilas bertumpu pada pakem kelompok ini: Weibull: R(t) = exp(-(t/eta)^beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal event tree sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar event tree sekilas diambil kasus yang memuat event tree sekilas, lalu event tree sekilas dikerjakan mengikuti pakem availability = MTBF / (MTBF + MTTR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data event tree sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga event tree sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar event tree sekilas. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung event tree sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar event tree sekilas dengan pakem redundansi paralel menaikkan keandalan sistem; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian pertanyaan terbuka seputar event tree sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok event tree sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam event tree sekilas dalam pertanyaan terbuka seputar event tree sekilas</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah event tree sekilas, dibaca persis dalam pakem kelompok Teknik Keandalan: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Istilah penyusunnya — event tree sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar event tree sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MTBF = eta x Gamma(1 + 1/beta). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks event tree sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada event tree sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar event tree sekilas yang memuat event tree sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan diterapkan pada event tree sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada event tree sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada event tree sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar event tree sekilas. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait event tree sekilas") dan subbab berikutnya ("Sintesis sementara mengenai event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem redundansi paralel menaikkan keandalan sistem dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian pertanyaan terbuka seputar event tree sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil event tree sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai event tree sekilas dalam pertanyaan terbuka seputar event tree sekilas</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah event tree sekilas, dibaca persis dalam pakem kelompok Teknik Keandalan: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Unsur istilah yang menyusunnya (event tree sekilas) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar event tree sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MTBF = eta x Gamma(1 + 1/beta). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks event tree sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada event tree sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar event tree sekilas yang memuat event tree sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem Weibull: R(t) = exp(-(t/eta)^beta) diterapkan pada event tree sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada event tree sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada event tree sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar event tree sekilas untuk dipakai pada bab berikutnya, "Mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva bak mandi: awal, acak, aus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar fault tree analysis (FTA): top event, gerbang AND/OR, basic; Batas keabsahan dan kegagalan model fault tree analysis (FTA): top event, gerbang AND/OR, basic; Salah tafsir yang lazim mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fault tree analysis (FTA): top event, gerbang AND/OR, basic secara tepat dalam rangkaian mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fault tree analysis (FTA): top event — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fault tree analysis (FTA): top event dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fault tree analysis (FTA): top event, gerbang AND/OR, basic, dibaca persis dalam pakem kelompok Teknik Keandalan: Weibull: R(t) = exp(-(t/eta)^beta). Unsur istilah yang menyusunnya (fault tree analysis (FTA): top event; gerbang AND/OR; basic) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva bak mandi: awal, acak, aus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fault tree analysis (FTA): top event, gerbang AND/OR, basic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic yang memuat fault tree analysis (FTA): top event: diketahui dan ditanyakan ditulis lebih dulu, pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu diterapkan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fault tree analysis (FTA): top event diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, fault tree analysis (FTA): top event, gerbang AND/OR, basic meletakkan bekal bagi seluruh rangkaian mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar fault tree analysis (FTA): top event, gerbang AND/OR, basic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fault tree analysis (FTA): top event, gerbang AND/OR, basic secara tepat dalam rangkaian mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai fault tree analysis (FTA): top event — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok hubungan dasar fault tree analysis (FTA): top event pada subbab ini</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fault tree analysis (FTA): top event, gerbang AND/OR, basic dipahami mengikuti pakem kelompok Teknik Keandalan — Weibull: R(t) = exp(-(t/eta)^beta). Unsur istilah yang menyusunnya (fault tree analysis (FTA): top event; gerbang AND/OR; basic) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fault tree analysis (FTA): top event, gerbang AND/OR, basic bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fault tree analysis (FTA): top event, gerbang AND/OR, basic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic diambil kasus yang memuat fault tree analysis (FTA): top event, lalu fault tree analysis (FTA): top event, gerbang AND/OR, basic dikerjakan mengikuti pakem kurva bak mandi: awal, acak, aus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fault tree analysis (FTA): top event dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fault tree analysis (FTA): top event, gerbang AND/OR, basic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab sebelumnya ("Pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, fault tree analysis (FTA): top event, gerbang AND/OR, basic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model fault tree analysis (FTA): top event, gerbang AND/OR, basic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic dengan pakem availability = MTBF / (MTBF + MTTR); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, kekeliruan khas pembaca adalah tertukar antara fault tree analysis (FTA): top event dan gerbang AND/OR, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fault tree analysis (FTA): top event, gerbang AND/OR, basic secara tepat dalam rangkaian mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Pada akhir subbab, pembaca sanggup membedakan fault tree analysis (FTA): top event dari gerbang AND/OR dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok kegagalan model fault tree analysis (FTA): top event pada subbab ini</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fault tree analysis (FTA): top event, gerbang AND/OR, basic sebagaimana dirumuskan pakem kelompok Teknik Keandalan: MTBF = eta x Gamma(1 + 1/beta). Istilah penyusunnya — fault tree analysis (FTA): top event; gerbang AND/OR; basic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fault tree analysis (FTA): top event, gerbang AND/OR, basic diringkas oleh pakem kelompok berikut: Weibull: R(t) = exp(-(t/eta)^beta). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fault tree analysis (FTA): top event, gerbang AND/OR, basic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fault tree analysis (FTA): top event dari awal sampai akhir: rumusan soal, penerapan pakem redundansi paralel menaikkan keandalan sistem pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fault tree analysis (FTA): top event yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fault tree analysis (FTA): top event, gerbang AND/OR, basic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fault tree analysis (FTA): top event, gerbang AND/OR, basic") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar fault tree analysis (FTA): top event, gerbang AND/OR, basic" sebagai bekal masuk; tanpa bekal itu, fault tree analysis (FTA): top event, gerbang AND/OR, basic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fault tree analysis (FTA): top event, gerbang AND/OR, basic sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fault tree analysis (FTA): top event, gerbang AND/OR, basic secara tepat dalam rangkaian mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fault tree analysis (FTA): top event tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fault tree analysis (FTA): top event dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fault tree analysis (FTA): top event, gerbang AND/OR, basic dipahami mengikuti pakem kelompok Teknik Keandalan — Weibull: R(t) = exp(-(t/eta)^beta). Pembaca dikenalkan pada kosakata pokoknya — fault tree analysis (FTA): top event; gerbang AND/OR; basic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fault tree analysis (FTA): top event, gerbang AND/OR, basic bertumpu pada pakem kelompok ini: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fault tree analysis (FTA): top event, gerbang AND/OR, basic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic diambil kasus yang memuat fault tree analysis (FTA): top event, lalu fault tree analysis (FTA): top event, gerbang AND/OR, basic dikerjakan mengikuti pakem kurva bak mandi: awal, acak, aus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fault tree analysis (FTA): top event dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fault tree analysis (FTA): top event, gerbang AND/OR, basic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fault tree analysis (FTA): top event, gerbang AND/OR, basic") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model fault tree analysis (FTA): top event, gerbang AND/OR, basic" sebagai bekal masuk; tanpa bekal itu, fault tree analysis (FTA): top event, gerbang AND/OR, basic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan fault tree analysis (FTA): top event, gerbang AND/OR, basic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic dengan pakem availability = MTBF / (MTBF + MTTR); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, kekeliruan khas pembaca adalah tertukar antara fault tree analysis (FTA): top event dan gerbang AND/OR, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fault tree analysis (FTA): top event, gerbang AND/OR, basic secara tepat dalam rangkaian mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil fault tree analysis (FTA): top event dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fault tree analysis (FTA): top event dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: Weibull: R(t) = exp(-(t/eta)^beta); dimensi hitung terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti fault tree analysis (FTA): top event, gerbang AND/OR, basic sebagaimana dirumuskan pakem kelompok Teknik Keandalan: availability = MTBF / (MTBF + MTTR). Pembaca dikenalkan pada kosakata pokoknya — fault tree analysis (FTA): top event; gerbang AND/OR; basic — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur fault tree analysis (FTA): top event, gerbang AND/OR, basic diringkas oleh pakem kelompok berikut: kurva bak mandi: awal, acak, aus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi fault tree analysis (FTA): top event, gerbang AND/OR, basic pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus fault tree analysis (FTA): top event dari awal sampai akhir: rumusan soal, penerapan pakem Weibull: R(t) = exp(-(t/eta)^beta) pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data fault tree analysis (FTA): top event yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang fault tree analysis (FTA): top event, gerbang AND/OR, basic dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic" sebagai bekal masuk; tanpa bekal itu, fault tree analysis (FTA): top event, gerbang AND/OR, basic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil fault tree analysis (FTA): top event, gerbang AND/OR, basic sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada fault tree analysis (FTA): top event, gerbang AND/OR, basic rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kurva bak mandi: awal, acak, aus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fault tree analysis (FTA): top event, gerbang AND/OR, basic secara tepat dalam rangkaian mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Pada akhir subbab, pembaca sanggup membedakan fault tree analysis (FTA): top event dari gerbang AND/OR dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fault tree analysis (FTA): top event dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah fault tree analysis (FTA): top event, gerbang AND/OR, basic, dibaca persis dalam pakem kelompok Teknik Keandalan: availability = MTBF / (MTBF + MTTR). Istilah penyusunnya — fault tree analysis (FTA): top event; gerbang AND/OR; basic — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: redundansi paralel menaikkan keandalan sistem. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks fault tree analysis (FTA): top event, gerbang AND/OR, basic.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic yang memuat fault tree analysis (FTA): top event: diketahui dan ditanyakan ditulis lebih dulu, pakem MTBF = eta x Gamma(1 + 1/beta) diterapkan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada fault tree analysis (FTA): top event diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada fault tree analysis (FTA): top event, gerbang AND/OR, basic, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fault tree analysis (FTA): top event, gerbang AND/OR, basic") dan subbab berikutnya ("Sintesis sementara mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan fault tree analysis (FTA): top event, gerbang AND/OR, basic" sebagai bekal masuk; tanpa bekal itu, fault tree analysis (FTA): top event, gerbang AND/OR, basic kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem Weibull: R(t) = exp(-(t/eta)^beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan fault tree analysis (FTA): top event, gerbang AND/OR, basic secara tepat dalam rangkaian mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok fault tree analysis (FTA): top event tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fault tree analysis (FTA): top event dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: fault tree analysis (FTA): top event, gerbang AND/OR, basic dipahami mengikuti pakem kelompok Teknik Keandalan — MTBF = eta x Gamma(1 + 1/beta). Unsur istilah yang menyusunnya (fault tree analysis (FTA): top event; gerbang AND/OR; basic) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada fault tree analysis (FTA): top event, gerbang AND/OR, basic bertumpu pada pakem kelompok ini: availability = MTBF / (MTBF + MTTR). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal fault tree analysis (FTA): top event, gerbang AND/OR, basic dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic diambil kasus yang memuat fault tree analysis (FTA): top event, lalu fault tree analysis (FTA): top event, gerbang AND/OR, basic dikerjakan mengikuti pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data fault tree analysis (FTA): top event dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga fault tree analysis (FTA): top event, gerbang AND/OR, basic harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic" sebagai bekal masuk; tanpa bekal itu, fault tree analysis (FTA): top event, gerbang AND/OR, basic kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic untuk dipakai pada bab berikutnya, "Diagram blok keandalan (RBD): seri, paralel, k-out-of-n". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic dengan pakem redundansi paralel menaikkan keandalan sistem; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n; Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah; Bukti, data, dan contoh pendukung diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagram blok keandalan (RBD): seri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian diagram blok keandalan (RBD): seri dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagram blok keandalan (RBD): seri, paralel, k-out-of-n, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n yang memuat diagram blok keandalan (RBD): seri: diketahui dan ditanyakan ditulis lebih dulu, pakem MTBF = eta x Gamma(1 + 1/beta) diterapkan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagram blok keandalan (RBD): seri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, diagram blok keandalan (RBD): seri, paralel, k-out-of-n meletakkan bekal bagi seluruh rangkaian diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagram blok keandalan (RBD): seri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok hubungan dasar diagram blok keandalan (RBD): seri pada subbab ini</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Kerangka: Weibull: R(t) = exp(-(t/eta)^beta); dimensi hitung terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagram blok keandalan (RBD): seri, paralel, k-out-of-n, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (diagram blok keandalan (RBD): seri; paralel; k-out-of-n) diurai lebih dulu, sebab kekeliruan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n yang memuat diagram blok keandalan (RBD): seri: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva bak mandi: awal, acak, aus diterapkan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagram blok keandalan (RBD): seri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem Weibull: R(t) = exp(-(t/eta)^beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagram blok keandalan (RBD): seri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme diagram blok keandalan (RBD): seri dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n langkah demi langkah pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagram blok keandalan (RBD): seri, paralel, k-out-of-n, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di diagram blok keandalan (RBD): seri, paralel, k-out-of-n, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n yang memuat diagram blok keandalan (RBD): seri: diketahui dan ditanyakan ditulis lebih dulu, pakem Weibull: R(t) = exp(-(t/eta)^beta) diterapkan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagram blok keandalan (RBD): seri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Bukti, data, dan contoh pendukung diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem MTBF = eta x Gamma(1 + 1/beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagram blok keandalan (RBD): seri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung diagram blok keandalan (RBD): seri pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagram blok keandalan (RBD): seri, paralel, k-out-of-n, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di diagram blok keandalan (RBD): seri, paralel, k-out-of-n, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n yang memuat diagram blok keandalan (RBD): seri: diketahui dan ditanyakan ditulis lebih dulu, pakem availability = MTBF / (MTBF + MTTR) diterapkan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagram blok keandalan (RBD): seri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem Weibull: R(t) = exp(-(t/eta)^beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagram blok keandalan (RBD): seri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait diagram blok keandalan (RBD): seri dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagram blok keandalan (RBD): seri, paralel, k-out-of-n dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (diagram blok keandalan (RBD): seri; paralel; k-out-of-n) diurai lebih dulu, sebab kekeliruan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi diagram blok keandalan (RBD): seri, paralel, k-out-of-n diambil kasus yang memuat diagram blok keandalan (RBD): seri, lalu diagram blok keandalan (RBD): seri, paralel, k-out-of-n dikerjakan mengikuti pakem availability = MTBF / (MTBF + MTTR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagram blok keandalan (RBD): seri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagram blok keandalan (RBD): seri, paralel, k-out-of-n harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan pakem kurva bak mandi: awal, acak, aus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Pada akhir subbab, pembaca sanggup membedakan diagram blok keandalan (RBD): seri dari paralel dan memilih pendekatan yang tepat untuk masing-masing di dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: Weibull: R(t) = exp(-(t/eta)^beta); kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagram blok keandalan (RBD): seri, paralel, k-out-of-n, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (diagram blok keandalan (RBD): seri; paralel; k-out-of-n) diurai lebih dulu, sebab kekeliruan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n yang memuat diagram blok keandalan (RBD): seri: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva bak mandi: awal, acak, aus diterapkan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagram blok keandalan (RBD): seri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem MTBF = eta x Gamma(1 + 1/beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagram blok keandalan (RBD): seri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; kerangka kerja terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagram blok keandalan (RBD): seri, paralel, k-out-of-n dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di diagram blok keandalan (RBD): seri, paralel, k-out-of-n, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi diagram blok keandalan (RBD): seri, paralel, k-out-of-n diambil kasus yang memuat diagram blok keandalan (RBD): seri, lalu diagram blok keandalan (RBD): seri, paralel, k-out-of-n dikerjakan mengikuti pakem kurva bak mandi: awal, acak, aus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagram blok keandalan (RBD): seri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagram blok keandalan (RBD): seri, paralel, k-out-of-n harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal diagram blok keandalan (RBD): seri, paralel, k-out-of-n untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada event tree sekilas". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan pakem MTBF = eta x Gamma(1 + 1/beta); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Parameter penentu dan sensitivitasnya pada event tree sekilas</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian event tree sekilas dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar event tree sekilas; Sejarah singkat pemahaman tentang event tree sekilas; Teknik pengukuran yang terkait dengan event tree sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada event tree sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian event tree sekilas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada event tree sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil event tree sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian event tree sekilas dalam parameter penentu dan sensitivitasnya pada event tree sekilas</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: event tree sekilas dipahami mengikuti pakem kelompok Teknik Keandalan — kurva bak mandi: awal, acak, aus. Unsur istilah yang menyusunnya (event tree sekilas) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada event tree sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada event tree sekilas bertumpu pada pakem kelompok ini: availability = MTBF / (MTBF + MTTR). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal event tree sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada event tree sekilas diambil kasus yang memuat event tree sekilas, lalu event tree sekilas dikerjakan mengikuti pakem redundansi paralel menaikkan keandalan sistem sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data event tree sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga event tree sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, event tree sekilas meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada event tree sekilas. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada event tree sekilas dengan pakem MTBF = eta x Gamma(1 + 1/beta); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada event tree sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok event tree sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada event tree sekilas</li>
    <li>Pokok hubungan dasar event tree sekilas pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: event tree sekilas dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (event tree sekilas) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada event tree sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada event tree sekilas bertumpu pada pakem kelompok ini: Weibull: R(t) = exp(-(t/eta)^beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal event tree sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada event tree sekilas diambil kasus yang memuat event tree sekilas, lalu event tree sekilas dikerjakan mengikuti pakem availability = MTBF / (MTBF + MTTR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data event tree sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga event tree sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada event tree sekilas. Ruang subbab sebelumnya ("Pengertian event tree sekilas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian event tree sekilas dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada event tree sekilas dengan pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada event tree sekilas, kekeliruan khas pembaca adalah tertukar antara event tree sekilas dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada event tree sekilas. Pada akhir subbab, pembaca sanggup membedakan event tree sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada event tree sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang event tree sekilas dalam parameter penentu dan sensitivitasnya pada event tree sekilas</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: event tree sekilas dipahami mengikuti pakem kelompok Teknik Keandalan — beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Istilah penyusunnya — event tree sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada event tree sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada event tree sekilas bertumpu pada pakem kelompok ini: MTBF = eta x Gamma(1 + 1/beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal event tree sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada event tree sekilas diambil kasus yang memuat event tree sekilas, lalu event tree sekilas dikerjakan mengikuti pakem Weibull: R(t) = exp(-(t/eta)^beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data event tree sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga event tree sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada event tree sekilas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar event tree sekilas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada event tree sekilas dengan pakem redundansi paralel menaikkan keandalan sistem; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada event tree sekilas. Pada akhir subbab, pembaca sanggup membedakan event tree sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada event tree sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan event tree sekilas dalam parameter penentu dan sensitivitasnya pada event tree sekilas</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti event tree sekilas sebagaimana dirumuskan pakem kelompok Teknik Keandalan: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Unsur istilah yang menyusunnya (event tree sekilas) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada event tree sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur event tree sekilas diringkas oleh pakem kelompok berikut: availability = MTBF / (MTBF + MTTR). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi event tree sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus event tree sekilas dari awal sampai akhir: rumusan soal, penerapan pakem kurva bak mandi: awal, acak, aus pada event tree sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data event tree sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang event tree sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada event tree sekilas. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang event tree sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam event tree sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem redundansi paralel menaikkan keandalan sistem; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil event tree sekilas sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada event tree sekilas rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada event tree sekilas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem availability = MTBF / (MTBF + MTTR), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan event tree sekilas secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada event tree sekilas. Pada akhir subbab, pembaca sanggup membedakan event tree sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada event tree sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam event tree sekilas dalam parameter penentu dan sensitivitasnya pada event tree sekilas</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah event tree sekilas, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (event tree sekilas) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada event tree sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva bak mandi: awal, acak, aus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks event tree sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada event tree sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada event tree sekilas yang memuat event tree sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem availability = MTBF / (MTBF + MTTR) diterapkan pada event tree sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada event tree sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada event tree sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan event tree sekilas" sebagai bekal masuk; tanpa bekal itu, event tree sekilas kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada event tree sekilas untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem MTBF = eta x Gamma(1 + 1/beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n; Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata; Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n; Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Pada akhir subbab, pembaca sanggup membedakan diagram blok keandalan (RBD): seri dari paralel dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok hubungan dasar diagram blok keandalan (RBD): seri pada subbab ini</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagram blok keandalan (RBD): seri, paralel, k-out-of-n, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (diagram blok keandalan (RBD): seri; paralel; k-out-of-n) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n yang memuat diagram blok keandalan (RBD): seri: diketahui dan ditanyakan ditulis lebih dulu, pakem Weibull: R(t) = exp(-(t/eta)^beta) diterapkan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagram blok keandalan (RBD): seri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab berikutnya ("Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, diagram blok keandalan (RBD): seri, paralel, k-out-of-n meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ke depan, hasilnya diteruskan ke "Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva bak mandi: awal, acak, aus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagram blok keandalan (RBD): seri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan diagram blok keandalan (RBD): seri dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada kasus nyata pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagram blok keandalan (RBD): seri, paralel, k-out-of-n diringkas oleh pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagram blok keandalan (RBD): seri dari awal sampai akhir: rumusan soal, penerapan pakem availability = MTBF / (MTBF + MTTR) pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagram blok keandalan (RBD): seri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagram blok keandalan (RBD): seri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait diagram blok keandalan (RBD): seri dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagram blok keandalan (RBD): seri, paralel, k-out-of-n dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (diagram blok keandalan (RBD): seri; paralel; k-out-of-n) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n diambil kasus yang memuat diagram blok keandalan (RBD): seri, lalu diagram blok keandalan (RBD): seri, paralel, k-out-of-n dikerjakan mengikuti pakem MTBF = eta x Gamma(1 + 1/beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagram blok keandalan (RBD): seri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagram blok keandalan (RBD): seri, paralel, k-out-of-n harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan pakem kurva bak mandi: awal, acak, aus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagram blok keandalan (RBD): seri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagram blok keandalan (RBD): seri, paralel, k-out-of-n, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n yang memuat diagram blok keandalan (RBD): seri: diketahui dan ditanyakan ditulis lebih dulu, pakem Weibull: R(t) = exp(-(t/eta)^beta) diterapkan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagram blok keandalan (RBD): seri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem availability = MTBF / (MTBF + MTTR) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagram blok keandalan (RBD): seri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagram blok keandalan (RBD): seri, paralel, k-out-of-n, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n yang memuat diagram blok keandalan (RBD): seri: diketahui dan ditanyakan ditulis lebih dulu, pakem MTBF = eta x Gamma(1 + 1/beta) diterapkan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagram blok keandalan (RBD): seri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Sintesis sementara mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva bak mandi: awal, acak, aus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagram blok keandalan (RBD): seri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai diagram blok keandalan (RBD): seri dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagram blok keandalan (RBD): seri, paralel, k-out-of-n, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n yang memuat diagram blok keandalan (RBD): seri: diketahui dan ditanyakan ditulis lebih dulu, pakem availability = MTBF / (MTBF + MTTR) diterapkan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagram blok keandalan (RBD): seri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva bak mandi: awal, acak, aus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah; Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata; Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n; Salah tafsir yang lazim mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Pada akhir subbab, pembaca sanggup membedakan diagram blok keandalan (RBD): seri dari paralel dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme diagram blok keandalan (RBD): seri dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n langkah demi langkah pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagram blok keandalan (RBD): seri, paralel, k-out-of-n, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n yang memuat diagram blok keandalan (RBD): seri: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva bak mandi: awal, acak, aus diterapkan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagram blok keandalan (RBD): seri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab berikutnya ("Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, diagram blok keandalan (RBD): seri, paralel, k-out-of-n meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ke depan, hasilnya diteruskan ke "Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem Weibull: R(t) = exp(-(t/eta)^beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagram blok keandalan (RBD): seri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan diagram blok keandalan (RBD): seri dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada kasus nyata pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — diagram blok keandalan (RBD): seri; paralel; k-out-of-n — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagram blok keandalan (RBD): seri, paralel, k-out-of-n diringkas oleh pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagram blok keandalan (RBD): seri dari awal sampai akhir: rumusan soal, penerapan pakem MTBF = eta x Gamma(1 + 1/beta) pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagram blok keandalan (RBD): seri yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem availability = MTBF / (MTBF + MTTR); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagram blok keandalan (RBD): seri dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok kegagalan model diagram blok keandalan (RBD): seri pada subbab ini</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagram blok keandalan (RBD): seri, paralel, k-out-of-n, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (diagram blok keandalan (RBD): seri; paralel; k-out-of-n) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n yang memuat diagram blok keandalan (RBD): seri: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva bak mandi: awal, acak, aus diterapkan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagram blok keandalan (RBD): seri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Pada akhir subbab, pembaca sanggup membedakan diagram blok keandalan (RBD): seri dari paralel dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai diagram blok keandalan (RBD): seri dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagram blok keandalan (RBD): seri, paralel, k-out-of-n dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (diagram blok keandalan (RBD): seri; paralel; k-out-of-n) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n diambil kasus yang memuat diagram blok keandalan (RBD): seri, lalu diagram blok keandalan (RBD): seri, paralel, k-out-of-n dikerjakan mengikuti pakem availability = MTBF / (MTBF + MTTR) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagram blok keandalan (RBD): seri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagram blok keandalan (RBD): seri, paralel, k-out-of-n harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, kekeliruan khas pembaca adalah tertukar antara diagram blok keandalan (RBD): seri dan paralel, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagram blok keandalan (RBD): seri — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagram blok keandalan (RBD): seri, paralel, k-out-of-n, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (diagram blok keandalan (RBD): seri; paralel; k-out-of-n) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagram blok keandalan (RBD): seri, paralel, k-out-of-n.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n yang memuat diagram blok keandalan (RBD): seri: diketahui dan ditanyakan ditulis lebih dulu, pakem availability = MTBF / (MTBF + MTTR) diterapkan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagram blok keandalan (RBD): seri diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagram blok keandalan (RBD): seri, paralel, k-out-of-n secara tepat dalam rangkaian salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagram blok keandalan (RBD): seri tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagram blok keandalan (RBD): seri, paralel, k-out-of-n dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (diagram blok keandalan (RBD): seri; paralel; k-out-of-n) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagram blok keandalan (RBD): seri, paralel, k-out-of-n bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n diambil kasus yang memuat diagram blok keandalan (RBD): seri, lalu diagram blok keandalan (RBD): seri, paralel, k-out-of-n dikerjakan mengikuti pakem kurva bak mandi: awal, acak, aus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagram blok keandalan (RBD): seri dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagram blok keandalan (RBD): seri, paralel, k-out-of-n harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n" sebagai bekal masuk; tanpa bekal itu, diagram blok keandalan (RBD): seri, paralel, k-out-of-n kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n untuk dipakai pada bab berikutnya, "Studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n dengan pakem MTBF = eta x Gamma(1 + 1/beta); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah; Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen; Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen; Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil perhitungan R(t) sistem dari komponen dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah perhitungan R(t) sistem dari komponen, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (perhitungan R(t) sistem dari komponen) diurai lebih dulu, sebab kekeliruan pada studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: availability = MTBF / (MTBF + MTTR). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks perhitungan R(t) sistem dari komponen.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada perhitungan R(t) sistem dari komponen, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata yang memuat perhitungan R(t) sistem dari komponen: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva bak mandi: awal, acak, aus diterapkan pada perhitungan R(t) sistem dari komponen baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada perhitungan R(t) sistem dari komponen diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada perhitungan R(t) sistem dari komponen, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, perhitungan R(t) sistem dari komponen meletakkan bekal bagi seluruh rangkaian studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem MTBF = eta x Gamma(1 + 1/beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada perhitungan R(t) sistem dari komponen ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (availability = MTBF / (MTBF + MTTR)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai perhitungan R(t) sistem dari komponen — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perhitungan R(t) sistem dari komponen sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — perhitungan R(t) sistem dari komponen — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perhitungan R(t) sistem dari komponen diringkas oleh pakem kelompok berikut: kurva bak mandi: awal, acak, aus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perhitungan R(t) sistem dari komponen pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perhitungan R(t) sistem dari komponen dari awal sampai akhir: rumusan soal, penerapan pakem availability = MTBF / (MTBF + MTTR) pada perhitungan R(t) sistem dari komponen, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perhitungan R(t) sistem dari komponen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perhitungan R(t) sistem dari komponen dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perhitungan R(t) sistem dari komponen sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada perhitungan R(t) sistem dari komponen rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kurva bak mandi: awal, acak, aus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai perhitungan R(t) sistem dari komponen — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</li>
    <li>Pokok kegagalan model perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perhitungan R(t) sistem dari komponen dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — perhitungan R(t) sistem dari komponen — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perhitungan R(t) sistem dari komponen bertumpu pada pakem kelompok ini: MTBF = eta x Gamma(1 + 1/beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perhitungan R(t) sistem dari komponen dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata diambil kasus yang memuat perhitungan R(t) sistem dari komponen, lalu perhitungan R(t) sistem dari komponen dikerjakan mengikuti pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perhitungan R(t) sistem dari komponen dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perhitungan R(t) sistem dari komponen harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata dengan pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perhitungan R(t) sistem dari komponen, kekeliruan khas pembaca adalah tertukar antara perhitungan R(t) sistem dari komponen dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai perhitungan R(t) sistem dari komponen — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; dimensi hitung terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perhitungan R(t) sistem dari komponen dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — perhitungan R(t) sistem dari komponen — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perhitungan R(t) sistem dari komponen bertumpu pada pakem kelompok ini: Weibull: R(t) = exp(-(t/eta)^beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perhitungan R(t) sistem dari komponen dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata diambil kasus yang memuat perhitungan R(t) sistem dari komponen, lalu perhitungan R(t) sistem dari komponen dikerjakan mengikuti pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perhitungan R(t) sistem dari komponen dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perhitungan R(t) sistem dari komponen harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata dengan pakem availability = MTBF / (MTBF + MTTR); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perhitungan R(t) sistem dari komponen, kekeliruan khas pembaca adalah tertukar antara perhitungan R(t) sistem dari komponen dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil perhitungan R(t) sistem dari komponen dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perhitungan R(t) sistem dari komponen dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — perhitungan R(t) sistem dari komponen — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perhitungan R(t) sistem dari komponen bertumpu pada pakem kelompok ini: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perhitungan R(t) sistem dari komponen dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata diambil kasus yang memuat perhitungan R(t) sistem dari komponen, lalu perhitungan R(t) sistem dari komponen dikerjakan mengikuti pakem Weibull: R(t) = exp(-(t/eta)^beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perhitungan R(t) sistem dari komponen dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perhitungan R(t) sistem dari komponen harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Sintesis sementara mengenai perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata dengan pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perhitungan R(t) sistem dari komponen, kekeliruan khas pembaca adalah tertukar antara perhitungan R(t) sistem dari komponen dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil perhitungan R(t) sistem dari komponen dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perhitungan R(t) sistem dari komponen dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah perhitungan R(t) sistem dari komponen, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — perhitungan R(t) sistem dari komponen — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Weibull: R(t) = exp(-(t/eta)^beta). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks perhitungan R(t) sistem dari komponen.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada perhitungan R(t) sistem dari komponen, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata yang memuat perhitungan R(t) sistem dari komponen: diketahui dan ditanyakan ditulis lebih dulu, pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan diterapkan pada perhitungan R(t) sistem dari komponen baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada perhitungan R(t) sistem dari komponen diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada perhitungan R(t) sistem dari komponen, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem MTBF = eta x Gamma(1 + 1/beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada perhitungan R(t) sistem dari komponen ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Weibull: R(t) = exp(-(t/eta)^beta)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen; Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen; Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen; Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil perhitungan R(t) sistem dari komponen dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</li>
    <li>Pokok kegagalan model perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perhitungan R(t) sistem dari komponen dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — perhitungan R(t) sistem dari komponen — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perhitungan R(t) sistem dari komponen bertumpu pada pakem kelompok ini: kurva bak mandi: awal, acak, aus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perhitungan R(t) sistem dari komponen dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen diambil kasus yang memuat perhitungan R(t) sistem dari komponen, lalu perhitungan R(t) sistem dari komponen dikerjakan mengikuti pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perhitungan R(t) sistem dari komponen dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perhitungan R(t) sistem dari komponen harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, perhitungan R(t) sistem dari komponen meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen dengan pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perhitungan R(t) sistem dari komponen, kekeliruan khas pembaca adalah tertukar antara perhitungan R(t) sistem dari komponen dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perhitungan R(t) sistem dari komponen tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perhitungan R(t) sistem dari komponen sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (perhitungan R(t) sistem dari komponen) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perhitungan R(t) sistem dari komponen diringkas oleh pakem kelompok berikut: MTBF = eta x Gamma(1 + 1/beta). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perhitungan R(t) sistem dari komponen pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perhitungan R(t) sistem dari komponen dari awal sampai akhir: rumusan soal, penerapan pakem kurva bak mandi: awal, acak, aus pada perhitungan R(t) sistem dari komponen, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perhitungan R(t) sistem dari komponen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perhitungan R(t) sistem dari komponen dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perhitungan R(t) sistem dari komponen sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada perhitungan R(t) sistem dari komponen rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem MTBF = eta x Gamma(1 + 1/beta), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil perhitungan R(t) sistem dari komponen dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perhitungan R(t) sistem dari komponen sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (perhitungan R(t) sistem dari komponen) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perhitungan R(t) sistem dari komponen diringkas oleh pakem kelompok berikut: MTBF = eta x Gamma(1 + 1/beta). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perhitungan R(t) sistem dari komponen pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perhitungan R(t) sistem dari komponen dari awal sampai akhir: rumusan soal, penerapan pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan pada perhitungan R(t) sistem dari komponen, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perhitungan R(t) sistem dari komponen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perhitungan R(t) sistem dari komponen dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perhitungan R(t) sistem dari komponen sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada perhitungan R(t) sistem dari komponen rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem MTBF = eta x Gamma(1 + 1/beta), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Pada akhir subbab, pembaca sanggup membedakan perhitungan R(t) sistem dari komponen dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah perhitungan R(t) sistem dari komponen, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — perhitungan R(t) sistem dari komponen — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks perhitungan R(t) sistem dari komponen.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada perhitungan R(t) sistem dari komponen, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen yang memuat perhitungan R(t) sistem dari komponen: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva bak mandi: awal, acak, aus diterapkan pada perhitungan R(t) sistem dari komponen baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada perhitungan R(t) sistem dari komponen diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada perhitungan R(t) sistem dari komponen, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada perhitungan R(t) sistem dari komponen ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai perhitungan R(t) sistem dari komponen — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perhitungan R(t) sistem dari komponen sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (perhitungan R(t) sistem dari komponen) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perhitungan R(t) sistem dari komponen diringkas oleh pakem kelompok berikut: kurva bak mandi: awal, acak, aus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perhitungan R(t) sistem dari komponen pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perhitungan R(t) sistem dari komponen dari awal sampai akhir: rumusan soal, penerapan pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu pada perhitungan R(t) sistem dari komponen, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perhitungan R(t) sistem dari komponen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perhitungan R(t) sistem dari komponen dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam perhitungan R(t) sistem dari komponen", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perhitungan R(t) sistem dari komponen sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada perhitungan R(t) sistem dari komponen rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kurva bak mandi: awal, acak, aus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perhitungan R(t) sistem dari komponen secara tepat dalam rangkaian salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Pada akhir subbab, pembaca sanggup membedakan perhitungan R(t) sistem dari komponen dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam perhitungan R(t) sistem dari komponen dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perhitungan R(t) sistem dari komponen sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (perhitungan R(t) sistem dari komponen) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perhitungan R(t) sistem dari komponen diringkas oleh pakem kelompok berikut: kurva bak mandi: awal, acak, aus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perhitungan R(t) sistem dari komponen pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perhitungan R(t) sistem dari komponen dari awal sampai akhir: rumusan soal, penerapan pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu pada perhitungan R(t) sistem dari komponen, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perhitungan R(t) sistem dari komponen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perhitungan R(t) sistem dari komponen dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen" sebagai bekal masuk; tanpa bekal itu, perhitungan R(t) sistem dari komponen kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree". Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem availability = MTBF / (MTBF + MTTR); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perhitungan R(t) sistem dari komponen sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada perhitungan R(t) sistem dari komponen rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kurva bak mandi: awal, acak, aus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem kurva bak mandi: awal, acak, aus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree dengan pakem Weibull: R(t) = exp(-(t/eta)^beta); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Weibull: R(t) = exp(-(t/eta)^beta); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MTBF = eta x Gamma(1 + 1/beta). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem availability = MTBF / (MTBF + MTTR) diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (MTBF = eta x Gamma(1 + 1/beta)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem availability = MTBF / (MTBF + MTTR) pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva bak mandi: awal, acak, aus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: availability = MTBF / (MTBF + MTTR). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem beta &amp;lt; 1 kegagalan awal; beta &amp;gt; 1 keausan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree dengan pakem kurva bak mandi: awal, acak, aus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: MTBF = eta x Gamma(1 + 1/beta). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem Weibull: R(t) = exp(-(t/eta)^beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree dengan pakem keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teknik Keandalan — redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: availability = MTBF / (MTBF + MTTR). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem Weibull: R(t) = exp(-(t/eta)^beta) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree dengan pakem kurva bak mandi: awal, acak, aus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teknik Keandalan: redundansi paralel menaikkan keandalan sistem. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Weibull: R(t) = exp(-(t/eta)^beta). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva bak mandi: awal, acak, aus diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Teknik Keandalan. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem MTBF = eta x Gamma(1 + 1/beta) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
