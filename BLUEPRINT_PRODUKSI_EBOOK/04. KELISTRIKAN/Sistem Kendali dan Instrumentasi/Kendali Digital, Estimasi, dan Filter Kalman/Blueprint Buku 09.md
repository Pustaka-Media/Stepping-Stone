<h1>Sampling dan Aliasing: Nyquist Sampling Theorem</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Sampling frequency fs; Nyquist criterion fs›2f_max; aliasing; anti-aliasing filter; zero-order hold. TIDAK membahas ADC (dibahas di Buku 10, rumpun Kendali Digital, Estimasi, dan Filter Kalman)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: sampling dan Aliasing: Nyquist Sampling Theorem untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada zero-order hold". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Parameter penentu dan sensitivitasnya pada zero-order hold</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui mekanisme zero-order hold langkah demi langkah; Bukti, data, dan contoh pendukung zero-order hold; Penerapan zero-order hold pada kasus nyata; Pertanyaan terbuka terkait zero-order hold. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada zero-order hold sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme zero-order hold langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada zero-order hold. Pada akhir subbab, pembaca sanggup membedakan zero-order hold dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada zero-order hold.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme zero-order hold langkah demi langkah dalam parameter penentu dan sensitivitasnya pada zero-order hold</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — zero-order hold — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada zero-order hold. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada zero-order hold. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, zero-order hold meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada zero-order hold. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada zero-order hold rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada zero-order hold. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada zero-order hold. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai zero-order hold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada zero-order hold</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung zero-order hold pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah zero-order hold, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks zero-order hold.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada zero-order hold, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada zero-order hold yang memuat zero-order hold: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada zero-order hold baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada zero-order hold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada zero-order hold, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada zero-order hold dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme zero-order hold langkah demi langkah") dan subbab berikutnya ("Penerapan zero-order hold pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme zero-order hold langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan zero-order hold pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan zero-order hold pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada zero-order hold. Pada akhir subbab, pembaca sanggup membedakan zero-order hold dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada zero-order hold.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan zero-order hold pada kasus nyata dalam parameter penentu dan sensitivitasnya pada zero-order hold</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah zero-order hold, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks zero-order hold.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada zero-order hold, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada zero-order hold yang memuat zero-order hold: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada zero-order hold baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada zero-order hold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada zero-order hold, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada zero-order hold. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung zero-order hold") dan subbab berikutnya ("Pertanyaan terbuka terkait zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada zero-order hold ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (filter Kalman optimal secara statistik untuk derau Gaussian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada zero-order hold. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok zero-order hold tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait zero-order hold dalam parameter penentu dan sensitivitasnya pada zero-order hold</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada zero-order hold dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan zero-order hold pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan zero-order hold pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada zero-order hold. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok zero-order hold tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang zero-order hold dalam parameter penentu dan sensitivitasnya pada zero-order hold</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah zero-order hold, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — zero-order hold — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada zero-order hold. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks zero-order hold.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada zero-order hold, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada zero-order hold yang memuat zero-order hold: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada zero-order hold baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada zero-order hold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada zero-order hold, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada zero-order hold. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait zero-order hold") dan subbab berikutnya ("Sintesis sementara mengenai zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada zero-order hold. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok zero-order hold tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai zero-order hold dalam parameter penentu dan sensitivitasnya pada zero-order hold</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: zero-order hold dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada zero-order hold bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal zero-order hold dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada zero-order hold diambil kasus yang memuat zero-order hold, lalu zero-order hold dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data zero-order hold dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga zero-order hold harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada zero-order hold dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada zero-order hold untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar nyquist criterion fs›2f_max". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada zero-order hold dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pertanyaan terbuka seputar nyquist criterion fs›2f_max</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max; Mekanisme nyquist criterion fs›2f_max langkah demi langkah; Bukti, data, dan contoh pendukung nyquist criterion fs›2f_max. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar nyquist criterion fs›2f_max sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian pertanyaan terbuka seputar nyquist criterion fs›2f_max. Pada akhir subbab, pembaca sanggup membedakan nyquist criterion fs›2f_max dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian nyquist criterion fs›2f_max dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: nyquist criterion fs›2f_max dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada nyquist criterion fs›2f_max bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal nyquist criterion fs›2f_max dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar nyquist criterion fs›2f_max diambil kasus yang memuat nyquist criterion fs›2f_max, lalu nyquist criterion fs›2f_max dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data nyquist criterion fs›2f_max dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga nyquist criterion fs›2f_max harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, nyquist criterion fs›2f_max meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar nyquist criterion fs›2f_max. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar nyquist criterion fs›2f_max dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian pertanyaan terbuka seputar nyquist criterion fs›2f_max. Pada akhir subbab, pembaca sanggup membedakan nyquist criterion fs›2f_max dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max</li>
    <li>Pokok hubungan dasar nyquist criterion fs›2f_max pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti nyquist criterion fs›2f_max sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (nyquist criterion fs›2f_max) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar nyquist criterion fs›2f_max umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur nyquist criterion fs›2f_max diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi nyquist criterion fs›2f_max pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus nyquist criterion fs›2f_max dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada nyquist criterion fs›2f_max, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data nyquist criterion fs›2f_max yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang nyquist criterion fs›2f_max dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar nyquist criterion fs›2f_max dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme nyquist criterion fs›2f_max langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme nyquist criterion fs›2f_max langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil nyquist criterion fs›2f_max sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada nyquist criterion fs›2f_max rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme nyquist criterion fs›2f_max langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian pertanyaan terbuka seputar nyquist criterion fs›2f_max. Pada akhir subbab, pembaca sanggup membedakan nyquist criterion fs›2f_max dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme nyquist criterion fs›2f_max langkah demi langkah dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar nyquist criterion fs›2f_max yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max") dan subbab berikutnya ("Bukti, data, dan contoh pendukung nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada nyquist criterion fs›2f_max ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (filter Kalman optimal secara statistik untuk derau Gaussian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian pertanyaan terbuka seputar nyquist criterion fs›2f_max. Pada akhir subbab, pembaca sanggup membedakan nyquist criterion fs›2f_max dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung nyquist criterion fs›2f_max pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: nyquist criterion fs›2f_max dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada nyquist criterion fs›2f_max bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal nyquist criterion fs›2f_max dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar nyquist criterion fs›2f_max diambil kasus yang memuat nyquist criterion fs›2f_max, lalu nyquist criterion fs›2f_max dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data nyquist criterion fs›2f_max dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga nyquist criterion fs›2f_max harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar nyquist criterion fs›2f_max dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme nyquist criterion fs›2f_max langkah demi langkah") dan subbab berikutnya ("Penerapan nyquist criterion fs›2f_max pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme nyquist criterion fs›2f_max langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan nyquist criterion fs›2f_max pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar nyquist criterion fs›2f_max dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan nyquist criterion fs›2f_max pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian pertanyaan terbuka seputar nyquist criterion fs›2f_max. Pada akhir subbab, pembaca sanggup membedakan nyquist criterion fs›2f_max dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan nyquist criterion fs›2f_max pada kasus nyata dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar nyquist criterion fs›2f_max yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung nyquist criterion fs›2f_max") dan subbab berikutnya ("Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada nyquist criterion fs›2f_max ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian pertanyaan terbuka seputar nyquist criterion fs›2f_max. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai nyquist criterion fs›2f_max — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max</li>
    <li>Pokok kegagalan model nyquist criterion fs›2f_max pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: nyquist criterion fs›2f_max dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — nyquist criterion fs›2f_max — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada nyquist criterion fs›2f_max bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal nyquist criterion fs›2f_max dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar nyquist criterion fs›2f_max diambil kasus yang memuat nyquist criterion fs›2f_max, lalu nyquist criterion fs›2f_max dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data nyquist criterion fs›2f_max dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga nyquist criterion fs›2f_max harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar nyquist criterion fs›2f_max. Ruang subbab sebelumnya ("Penerapan nyquist criterion fs›2f_max pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan nyquist criterion fs›2f_max pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar nyquist criterion fs›2f_max untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang anti-aliasing filter". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar nyquist criterion fs›2f_max dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Batas keabsahan uraian tentang anti-aliasing filter</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian anti-aliasing filter dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung anti-aliasing filter; Penerapan anti-aliasing filter pada kasus nyata; Salah tafsir yang lazim mengenai anti-aliasing filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang anti-aliasing filter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian anti-aliasing filter dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian batas keabsahan uraian tentang anti-aliasing filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil anti-aliasing filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian anti-aliasing filter dalam batas keabsahan uraian tentang anti-aliasing filter</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: anti-aliasing filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (anti-aliasing filter) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang anti-aliasing filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada anti-aliasing filter bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal anti-aliasing filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang anti-aliasing filter diambil kasus yang memuat anti-aliasing filter, lalu anti-aliasing filter dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data anti-aliasing filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga anti-aliasing filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang anti-aliasing filter. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, anti-aliasing filter meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang anti-aliasing filter. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang anti-aliasing filter dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian batas keabsahan uraian tentang anti-aliasing filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok anti-aliasing filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang anti-aliasing filter</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung anti-aliasing filter pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: anti-aliasing filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — anti-aliasing filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang anti-aliasing filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada anti-aliasing filter bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal anti-aliasing filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang anti-aliasing filter diambil kasus yang memuat anti-aliasing filter, lalu anti-aliasing filter dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data anti-aliasing filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga anti-aliasing filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang anti-aliasing filter. Ruang subbab sebelumnya ("Pengertian anti-aliasing filter dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan anti-aliasing filter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian anti-aliasing filter dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan anti-aliasing filter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang anti-aliasing filter dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan anti-aliasing filter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian batas keabsahan uraian tentang anti-aliasing filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil anti-aliasing filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan anti-aliasing filter pada kasus nyata dalam batas keabsahan uraian tentang anti-aliasing filter</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah anti-aliasing filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — anti-aliasing filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang anti-aliasing filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks anti-aliasing filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada anti-aliasing filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang anti-aliasing filter yang memuat anti-aliasing filter: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada anti-aliasing filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada anti-aliasing filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada anti-aliasing filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang anti-aliasing filter. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung anti-aliasing filter") dan subbab berikutnya ("Salah tafsir yang lazim mengenai anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada anti-aliasing filter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian batas keabsahan uraian tentang anti-aliasing filter. Pada akhir subbab, pembaca sanggup membedakan anti-aliasing filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang anti-aliasing filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai anti-aliasing filter dalam batas keabsahan uraian tentang anti-aliasing filter</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti anti-aliasing filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — anti-aliasing filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang anti-aliasing filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur anti-aliasing filter diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi anti-aliasing filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus anti-aliasing filter dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada anti-aliasing filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data anti-aliasing filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang anti-aliasing filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang anti-aliasing filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan anti-aliasing filter pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan anti-aliasing filter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil anti-aliasing filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada anti-aliasing filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang anti-aliasing filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dualitas: desain pengamat cermin desain kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian batas keabsahan uraian tentang anti-aliasing filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai anti-aliasing filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait anti-aliasing filter dalam batas keabsahan uraian tentang anti-aliasing filter</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah anti-aliasing filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (anti-aliasing filter) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang anti-aliasing filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks anti-aliasing filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada anti-aliasing filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang anti-aliasing filter yang memuat anti-aliasing filter: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada anti-aliasing filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada anti-aliasing filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada anti-aliasing filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang anti-aliasing filter. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai anti-aliasing filter") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian batas keabsahan uraian tentang anti-aliasing filter. Pada akhir subbab, pembaca sanggup membedakan anti-aliasing filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang anti-aliasing filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan anti-aliasing filter dalam batas keabsahan uraian tentang anti-aliasing filter</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti anti-aliasing filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — anti-aliasing filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang anti-aliasing filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur anti-aliasing filter diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi anti-aliasing filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus anti-aliasing filter dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada anti-aliasing filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data anti-aliasing filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang anti-aliasing filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang anti-aliasing filter. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait anti-aliasing filter") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil anti-aliasing filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada anti-aliasing filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang anti-aliasing filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian batas keabsahan uraian tentang anti-aliasing filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil anti-aliasing filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam anti-aliasing filter dalam batas keabsahan uraian tentang anti-aliasing filter</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah anti-aliasing filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — anti-aliasing filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang anti-aliasing filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks anti-aliasing filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada anti-aliasing filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang anti-aliasing filter yang memuat anti-aliasing filter: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada anti-aliasing filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada anti-aliasing filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada anti-aliasing filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang anti-aliasing filter. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang anti-aliasing filter untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan anti-aliasing filter". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Contoh penerapan gagasan anti-aliasing filter</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian anti-aliasing filter dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar anti-aliasing filter; Penerapan anti-aliasing filter pada kasus nyata; Teknik pengukuran yang terkait dengan anti-aliasing filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan anti-aliasing filter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian anti-aliasing filter dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian contoh penerapan gagasan anti-aliasing filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil anti-aliasing filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian anti-aliasing filter dalam contoh penerapan gagasan anti-aliasing filter</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: anti-aliasing filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — anti-aliasing filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan anti-aliasing filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada anti-aliasing filter bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal anti-aliasing filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan anti-aliasing filter diambil kasus yang memuat anti-aliasing filter, lalu anti-aliasing filter dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data anti-aliasing filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga anti-aliasing filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan anti-aliasing filter. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, anti-aliasing filter meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan anti-aliasing filter. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan anti-aliasing filter dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian contoh penerapan gagasan anti-aliasing filter. Pada akhir subbab, pembaca sanggup membedakan anti-aliasing filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan anti-aliasing filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan anti-aliasing filter</li>
    <li>Pokok hubungan dasar anti-aliasing filter pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah anti-aliasing filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — anti-aliasing filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan anti-aliasing filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks anti-aliasing filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada anti-aliasing filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan anti-aliasing filter yang memuat anti-aliasing filter: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada anti-aliasing filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada anti-aliasing filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada anti-aliasing filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan anti-aliasing filter. Ruang subbab sebelumnya ("Pengertian anti-aliasing filter dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan anti-aliasing filter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian anti-aliasing filter dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan anti-aliasing filter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada anti-aliasing filter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan anti-aliasing filter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian contoh penerapan gagasan anti-aliasing filter. Pada akhir subbab, pembaca sanggup membedakan anti-aliasing filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan anti-aliasing filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan anti-aliasing filter pada kasus nyata dalam contoh penerapan gagasan anti-aliasing filter</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah anti-aliasing filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (anti-aliasing filter) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan anti-aliasing filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks anti-aliasing filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada anti-aliasing filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan anti-aliasing filter yang memuat anti-aliasing filter: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada anti-aliasing filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada anti-aliasing filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada anti-aliasing filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan anti-aliasing filter. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar anti-aliasing filter") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada anti-aliasing filter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dualitas: desain pengamat cermin desain kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian contoh penerapan gagasan anti-aliasing filter. Pada akhir subbab, pembaca sanggup membedakan anti-aliasing filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan anti-aliasing filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan anti-aliasing filter dalam contoh penerapan gagasan anti-aliasing filter</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti anti-aliasing filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (anti-aliasing filter) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan anti-aliasing filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur anti-aliasing filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi anti-aliasing filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus anti-aliasing filter dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada anti-aliasing filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data anti-aliasing filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang anti-aliasing filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan anti-aliasing filter. Ruang subbab sebelumnya ("Penerapan anti-aliasing filter pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan anti-aliasing filter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil anti-aliasing filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada anti-aliasing filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan anti-aliasing filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian contoh penerapan gagasan anti-aliasing filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil anti-aliasing filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam anti-aliasing filter dalam contoh penerapan gagasan anti-aliasing filter</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah anti-aliasing filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (anti-aliasing filter) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan anti-aliasing filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks anti-aliasing filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada anti-aliasing filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan anti-aliasing filter yang memuat anti-aliasing filter: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada anti-aliasing filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada anti-aliasing filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada anti-aliasing filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan anti-aliasing filter. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan anti-aliasing filter untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada zero-order hold". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Besaran dan hubungan kunci pada zero-order hold</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui bukti, data, dan contoh pendukung zero-order hold; Batas keabsahan dan kegagalan model zero-order hold; Pertanyaan terbuka terkait zero-order hold; Teknik pengukuran yang terkait dengan zero-order hold. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada zero-order hold sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian besaran dan hubungan kunci pada zero-order hold. Pada akhir subbab, pembaca sanggup membedakan zero-order hold dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada zero-order hold.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada zero-order hold</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung zero-order hold pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah zero-order hold, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — zero-order hold — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada zero-order hold. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks zero-order hold.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada zero-order hold, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada zero-order hold yang memuat zero-order hold: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada zero-order hold baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada zero-order hold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada zero-order hold, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada zero-order hold. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, zero-order hold meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada zero-order hold. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian besaran dan hubungan kunci pada zero-order hold. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok zero-order hold tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada zero-order hold</li>
    <li>Pokok kegagalan model zero-order hold pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: zero-order hold dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — zero-order hold — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada zero-order hold. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada zero-order hold bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal zero-order hold dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada zero-order hold diambil kasus yang memuat zero-order hold, lalu zero-order hold dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data zero-order hold dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga zero-order hold harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada zero-order hold. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung zero-order hold") dan subbab berikutnya ("Pertanyaan terbuka terkait zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada zero-order hold dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian besaran dan hubungan kunci pada zero-order hold. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai zero-order hold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait zero-order hold dalam besaran dan hubungan kunci pada zero-order hold</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: zero-order hold dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — zero-order hold — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada zero-order hold. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada zero-order hold bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal zero-order hold dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada zero-order hold diambil kasus yang memuat zero-order hold, lalu zero-order hold dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data zero-order hold dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga zero-order hold harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada zero-order hold. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model zero-order hold") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada zero-order hold dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian besaran dan hubungan kunci pada zero-order hold. Pada akhir subbab, pembaca sanggup membedakan zero-order hold dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada zero-order hold.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan zero-order hold dalam besaran dan hubungan kunci pada zero-order hold</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — zero-order hold — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada zero-order hold. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada zero-order hold. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait zero-order hold") dan subbab berikutnya ("Sintesis sementara mengenai zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada zero-order hold rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada zero-order hold. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian besaran dan hubungan kunci pada zero-order hold. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai zero-order hold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai zero-order hold dalam besaran dan hubungan kunci pada zero-order hold</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — zero-order hold — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada zero-order hold. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada zero-order hold. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada zero-order hold untuk dipakai pada bab berikutnya, "Keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max; Mekanisme nyquist criterion fs›2f_max langkah demi langkah; Bukti, data, dan contoh pendukung nyquist criterion fs›2f_max. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok nyquist criterion fs›2f_max tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian nyquist criterion fs›2f_max dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti nyquist criterion fs›2f_max sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur nyquist criterion fs›2f_max diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi nyquist criterion fs›2f_max pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus nyquist criterion fs›2f_max dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada nyquist criterion fs›2f_max, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data nyquist criterion fs›2f_max yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang nyquist criterion fs›2f_max dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, nyquist criterion fs›2f_max meletakkan bekal bagi seluruh rangkaian keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil nyquist criterion fs›2f_max sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok nyquist criterion fs›2f_max tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar nyquist criterion fs›2f_max pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti nyquist criterion fs›2f_max sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — nyquist criterion fs›2f_max — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur nyquist criterion fs›2f_max diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi nyquist criterion fs›2f_max pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus nyquist criterion fs›2f_max dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada nyquist criterion fs›2f_max, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data nyquist criterion fs›2f_max yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang nyquist criterion fs›2f_max dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme nyquist criterion fs›2f_max langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme nyquist criterion fs›2f_max langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil nyquist criterion fs›2f_max sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada nyquist criterion fs›2f_max rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem filter Kalman optimal secara statistik untuk derau Gaussian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme nyquist criterion fs›2f_max langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok nyquist criterion fs›2f_max tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme nyquist criterion fs›2f_max langkah demi langkah dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: nyquist criterion fs›2f_max dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (nyquist criterion fs›2f_max) diurai lebih dulu, sebab kekeliruan pada keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada nyquist criterion fs›2f_max bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal nyquist criterion fs›2f_max dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini diambil kasus yang memuat nyquist criterion fs›2f_max, lalu nyquist criterion fs›2f_max dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data nyquist criterion fs›2f_max dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga nyquist criterion fs›2f_max harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max") dan subbab berikutnya ("Bukti, data, dan contoh pendukung nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada nyquist criterion fs›2f_max, kekeliruan khas pembaca adalah tertukar antara nyquist criterion fs›2f_max dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil nyquist criterion fs›2f_max dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung nyquist criterion fs›2f_max pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: nyquist criterion fs›2f_max dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — nyquist criterion fs›2f_max — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada nyquist criterion fs›2f_max bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal nyquist criterion fs›2f_max dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini diambil kasus yang memuat nyquist criterion fs›2f_max, lalu nyquist criterion fs›2f_max dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data nyquist criterion fs›2f_max dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga nyquist criterion fs›2f_max harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme nyquist criterion fs›2f_max langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme nyquist criterion fs›2f_max langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai nyquist criterion fs›2f_max — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait nyquist criterion fs›2f_max dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (nyquist criterion fs›2f_max) diurai lebih dulu, sebab kekeliruan pada keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung nyquist criterion fs›2f_max") dan subbab berikutnya ("Sejarah singkat pemahaman tentang nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil nyquist criterion fs›2f_max dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang nyquist criterion fs›2f_max dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti nyquist criterion fs›2f_max sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — nyquist criterion fs›2f_max — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur nyquist criterion fs›2f_max diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi nyquist criterion fs›2f_max pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus nyquist criterion fs›2f_max dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada nyquist criterion fs›2f_max, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data nyquist criterion fs›2f_max yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang nyquist criterion fs›2f_max dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan nyquist criterion fs›2f_max dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Bukti dan data mengenai nyquist criterion fs›2f_max". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil nyquist criterion fs›2f_max sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Bukti dan data mengenai nyquist criterion fs›2f_max</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max; Mekanisme nyquist criterion fs›2f_max langkah demi langkah; Penerapan nyquist criterion fs›2f_max pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai nyquist criterion fs›2f_max sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian bukti dan data mengenai nyquist criterion fs›2f_max. Pada akhir subbab, pembaca sanggup membedakan nyquist criterion fs›2f_max dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai nyquist criterion fs›2f_max.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian nyquist criterion fs›2f_max dalam bukti dan data mengenai nyquist criterion fs›2f_max</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti nyquist criterion fs›2f_max sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur nyquist criterion fs›2f_max diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi nyquist criterion fs›2f_max pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus nyquist criterion fs›2f_max dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada nyquist criterion fs›2f_max, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data nyquist criterion fs›2f_max yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang nyquist criterion fs›2f_max dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai nyquist criterion fs›2f_max dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, nyquist criterion fs›2f_max meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai nyquist criterion fs›2f_max. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil nyquist criterion fs›2f_max sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian bukti dan data mengenai nyquist criterion fs›2f_max. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil nyquist criterion fs›2f_max dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai nyquist criterion fs›2f_max</li>
    <li>Pokok hubungan dasar nyquist criterion fs›2f_max pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti nyquist criterion fs›2f_max sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur nyquist criterion fs›2f_max diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi nyquist criterion fs›2f_max pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus nyquist criterion fs›2f_max dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada nyquist criterion fs›2f_max, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data nyquist criterion fs›2f_max yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang nyquist criterion fs›2f_max dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai nyquist criterion fs›2f_max. Ruang subbab sebelumnya ("Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme nyquist criterion fs›2f_max langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme nyquist criterion fs›2f_max langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil nyquist criterion fs›2f_max sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada nyquist criterion fs›2f_max rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai nyquist criterion fs›2f_max. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme nyquist criterion fs›2f_max langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian bukti dan data mengenai nyquist criterion fs›2f_max. Pada akhir subbab, pembaca sanggup membedakan nyquist criterion fs›2f_max dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai nyquist criterion fs›2f_max.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme nyquist criterion fs›2f_max langkah demi langkah dalam bukti dan data mengenai nyquist criterion fs›2f_max</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai nyquist criterion fs›2f_max yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai nyquist criterion fs›2f_max. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max") dan subbab berikutnya ("Penerapan nyquist criterion fs›2f_max pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan nyquist criterion fs›2f_max pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada nyquist criterion fs›2f_max ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan nyquist criterion fs›2f_max pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian bukti dan data mengenai nyquist criterion fs›2f_max. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil nyquist criterion fs›2f_max dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan nyquist criterion fs›2f_max pada kasus nyata dalam bukti dan data mengenai nyquist criterion fs›2f_max</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti nyquist criterion fs›2f_max sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (nyquist criterion fs›2f_max) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai nyquist criterion fs›2f_max umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur nyquist criterion fs›2f_max diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi nyquist criterion fs›2f_max pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus nyquist criterion fs›2f_max dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada nyquist criterion fs›2f_max, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data nyquist criterion fs›2f_max yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang nyquist criterion fs›2f_max dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai nyquist criterion fs›2f_max dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme nyquist criterion fs›2f_max langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme nyquist criterion fs›2f_max langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil nyquist criterion fs›2f_max sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada nyquist criterion fs›2f_max rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai nyquist criterion fs›2f_max. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian bukti dan data mengenai nyquist criterion fs›2f_max. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok nyquist criterion fs›2f_max tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang nyquist criterion fs›2f_max dalam bukti dan data mengenai nyquist criterion fs›2f_max</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai nyquist criterion fs›2f_max yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai nyquist criterion fs›2f_max. Ruang subbab sebelumnya ("Penerapan nyquist criterion fs›2f_max pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan nyquist criterion fs›2f_max pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian bukti dan data mengenai nyquist criterion fs›2f_max. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok nyquist criterion fs›2f_max tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max dalam bukti dan data mengenai nyquist criterion fs›2f_max</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — nyquist criterion fs›2f_max — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai nyquist criterion fs›2f_max. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai nyquist criterion fs›2f_max yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai nyquist criterion fs›2f_max. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang nyquist criterion fs›2f_max") dan subbab berikutnya ("Sintesis sementara mengenai nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian bukti dan data mengenai nyquist criterion fs›2f_max. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil nyquist criterion fs›2f_max dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai nyquist criterion fs›2f_max dalam bukti dan data mengenai nyquist criterion fs›2f_max</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: nyquist criterion fs›2f_max dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada nyquist criterion fs›2f_max bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal nyquist criterion fs›2f_max dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai nyquist criterion fs›2f_max diambil kasus yang memuat nyquist criterion fs›2f_max, lalu nyquist criterion fs›2f_max dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data nyquist criterion fs›2f_max dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga nyquist criterion fs›2f_max harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai nyquist criterion fs›2f_max. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai nyquist criterion fs›2f_max untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang zero-order hold". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai nyquist criterion fs›2f_max dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Batas keabsahan uraian tentang zero-order hold</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian zero-order hold dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar zero-order hold; Mekanisme zero-order hold langkah demi langkah; Bukti, data, dan contoh pendukung zero-order hold. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang zero-order hold sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian zero-order hold dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian batas keabsahan uraian tentang zero-order hold. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil zero-order hold dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian zero-order hold dalam batas keabsahan uraian tentang zero-order hold</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (zero-order hold) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang zero-order hold umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang zero-order hold. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, zero-order hold meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang zero-order hold. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian batas keabsahan uraian tentang zero-order hold. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil zero-order hold dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang zero-order hold</li>
    <li>Pokok hubungan dasar zero-order hold pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang zero-order hold. Ruang subbab sebelumnya ("Pengertian zero-order hold dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme zero-order hold langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian zero-order hold dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme zero-order hold langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada zero-order hold rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang zero-order hold. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme zero-order hold langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian batas keabsahan uraian tentang zero-order hold. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai zero-order hold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme zero-order hold langkah demi langkah dalam batas keabsahan uraian tentang zero-order hold</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: zero-order hold dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — zero-order hold — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang zero-order hold. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada zero-order hold bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal zero-order hold dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang zero-order hold diambil kasus yang memuat zero-order hold, lalu zero-order hold dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data zero-order hold dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga zero-order hold harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang zero-order hold dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar zero-order hold") dan subbab berikutnya ("Bukti, data, dan contoh pendukung zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang zero-order hold dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada zero-order hold, kekeliruan khas pembaca adalah tertukar antara zero-order hold dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian batas keabsahan uraian tentang zero-order hold. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok zero-order hold tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang zero-order hold</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung zero-order hold pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (zero-order hold) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang zero-order hold umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang zero-order hold. Ruang subbab sebelumnya ("Mekanisme zero-order hold langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme zero-order hold langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian batas keabsahan uraian tentang zero-order hold. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil zero-order hold dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang zero-order hold</li>
    <li>Pokok kegagalan model zero-order hold pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah zero-order hold, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks zero-order hold.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada zero-order hold, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang zero-order hold yang memuat zero-order hold: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada zero-order hold baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada zero-order hold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada zero-order hold, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang zero-order hold. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung zero-order hold") dan subbab berikutnya ("Pertanyaan terbuka terkait zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian batas keabsahan uraian tentang zero-order hold. Pada akhir subbab, pembaca sanggup membedakan zero-order hold dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang zero-order hold.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait zero-order hold dalam batas keabsahan uraian tentang zero-order hold</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah zero-order hold, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (zero-order hold) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang zero-order hold umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks zero-order hold.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada zero-order hold, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang zero-order hold yang memuat zero-order hold: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada zero-order hold baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada zero-order hold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada zero-order hold, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang zero-order hold. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model zero-order hold") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian batas keabsahan uraian tentang zero-order hold. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok zero-order hold tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam zero-order hold dalam batas keabsahan uraian tentang zero-order hold</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (zero-order hold) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang zero-order hold umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang zero-order hold dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang zero-order hold untuk dipakai pada bab berikutnya, "Mekanisme di balik anti-aliasing filter". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Mekanisme di balik anti-aliasing filter</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian anti-aliasing filter dan kedudukannya dalam bab ini; Penerapan anti-aliasing filter pada kasus nyata; Batas keabsahan dan kegagalan model anti-aliasing filter; Salah tafsir yang lazim mengenai anti-aliasing filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik anti-aliasing filter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian anti-aliasing filter dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian mekanisme di balik anti-aliasing filter. Pada akhir subbab, pembaca sanggup membedakan anti-aliasing filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik anti-aliasing filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian anti-aliasing filter dalam mekanisme di balik anti-aliasing filter</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah anti-aliasing filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — anti-aliasing filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik anti-aliasing filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks anti-aliasing filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada anti-aliasing filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik anti-aliasing filter yang memuat anti-aliasing filter: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada anti-aliasing filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada anti-aliasing filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada anti-aliasing filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik anti-aliasing filter dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan anti-aliasing filter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, anti-aliasing filter meletakkan bekal bagi seluruh rangkaian mekanisme di balik anti-aliasing filter. Ke depan, hasilnya diteruskan ke "Penerapan anti-aliasing filter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan anti-aliasing filter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian mekanisme di balik anti-aliasing filter. Pada akhir subbab, pembaca sanggup membedakan anti-aliasing filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik anti-aliasing filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan anti-aliasing filter pada kasus nyata dalam mekanisme di balik anti-aliasing filter</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: anti-aliasing filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — anti-aliasing filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik anti-aliasing filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada anti-aliasing filter bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal anti-aliasing filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik anti-aliasing filter diambil kasus yang memuat anti-aliasing filter, lalu anti-aliasing filter dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data anti-aliasing filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga anti-aliasing filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik anti-aliasing filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian anti-aliasing filter dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian anti-aliasing filter dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik anti-aliasing filter dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada anti-aliasing filter, kekeliruan khas pembaca adalah tertukar antara anti-aliasing filter dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian mekanisme di balik anti-aliasing filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok anti-aliasing filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik anti-aliasing filter</li>
    <li>Pokok kegagalan model anti-aliasing filter pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: anti-aliasing filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — anti-aliasing filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik anti-aliasing filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada anti-aliasing filter bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal anti-aliasing filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik anti-aliasing filter diambil kasus yang memuat anti-aliasing filter, lalu anti-aliasing filter dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data anti-aliasing filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga anti-aliasing filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik anti-aliasing filter. Ruang subbab sebelumnya ("Penerapan anti-aliasing filter pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan anti-aliasing filter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik anti-aliasing filter dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian mekanisme di balik anti-aliasing filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok anti-aliasing filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai anti-aliasing filter dalam mekanisme di balik anti-aliasing filter</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti anti-aliasing filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — anti-aliasing filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik anti-aliasing filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur anti-aliasing filter diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi anti-aliasing filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus anti-aliasing filter dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada anti-aliasing filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data anti-aliasing filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang anti-aliasing filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik anti-aliasing filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model anti-aliasing filter") dan subbab berikutnya ("Pertanyaan terbuka terkait anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil anti-aliasing filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada anti-aliasing filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik anti-aliasing filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian mekanisme di balik anti-aliasing filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil anti-aliasing filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait anti-aliasing filter dalam mekanisme di balik anti-aliasing filter</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti anti-aliasing filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — anti-aliasing filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik anti-aliasing filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur anti-aliasing filter diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi anti-aliasing filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus anti-aliasing filter dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada anti-aliasing filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data anti-aliasing filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang anti-aliasing filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik anti-aliasing filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai anti-aliasing filter") dan subbab berikutnya ("Sejarah singkat pemahaman tentang anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil anti-aliasing filter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian mekanisme di balik anti-aliasing filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil anti-aliasing filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang anti-aliasing filter dalam mekanisme di balik anti-aliasing filter</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah anti-aliasing filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (anti-aliasing filter) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik anti-aliasing filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks anti-aliasing filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada anti-aliasing filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik anti-aliasing filter yang memuat anti-aliasing filter: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada anti-aliasing filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada anti-aliasing filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada anti-aliasing filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik anti-aliasing filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait anti-aliasing filter") dan subbab berikutnya ("Sintesis sementara mengenai anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian mekanisme di balik anti-aliasing filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok anti-aliasing filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai anti-aliasing filter dalam mekanisme di balik anti-aliasing filter</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti anti-aliasing filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — anti-aliasing filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik anti-aliasing filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur anti-aliasing filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi anti-aliasing filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus anti-aliasing filter dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada anti-aliasing filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data anti-aliasing filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang anti-aliasing filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik anti-aliasing filter. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik anti-aliasing filter untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami anti-aliasing filter". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil anti-aliasing filter sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Perbandingan pendekatan dalam memahami anti-aliasing filter</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian anti-aliasing filter dan kedudukannya dalam bab ini; Penerapan anti-aliasing filter pada kasus nyata; Salah tafsir yang lazim mengenai anti-aliasing filter; Teknik pengukuran yang terkait dengan anti-aliasing filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami anti-aliasing filter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian anti-aliasing filter dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian perbandingan pendekatan dalam memahami anti-aliasing filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai anti-aliasing filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian anti-aliasing filter dalam perbandingan pendekatan dalam memahami anti-aliasing filter</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti anti-aliasing filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (anti-aliasing filter) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami anti-aliasing filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur anti-aliasing filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi anti-aliasing filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus anti-aliasing filter dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada anti-aliasing filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data anti-aliasing filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang anti-aliasing filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami anti-aliasing filter. Ruang subbab berikutnya ("Penerapan anti-aliasing filter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, anti-aliasing filter meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami anti-aliasing filter. Ke depan, hasilnya diteruskan ke "Penerapan anti-aliasing filter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil anti-aliasing filter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan anti-aliasing filter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian perbandingan pendekatan dalam memahami anti-aliasing filter. Pada akhir subbab, pembaca sanggup membedakan anti-aliasing filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami anti-aliasing filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan anti-aliasing filter pada kasus nyata dalam perbandingan pendekatan dalam memahami anti-aliasing filter</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: anti-aliasing filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — anti-aliasing filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami anti-aliasing filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada anti-aliasing filter bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal anti-aliasing filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami anti-aliasing filter diambil kasus yang memuat anti-aliasing filter, lalu anti-aliasing filter dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data anti-aliasing filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga anti-aliasing filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami anti-aliasing filter. Ruang subbab sebelumnya ("Pengertian anti-aliasing filter dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian anti-aliasing filter dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami anti-aliasing filter dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada anti-aliasing filter, kekeliruan khas pembaca adalah tertukar antara anti-aliasing filter dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian perbandingan pendekatan dalam memahami anti-aliasing filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil anti-aliasing filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai anti-aliasing filter dalam perbandingan pendekatan dalam memahami anti-aliasing filter</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti anti-aliasing filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — anti-aliasing filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami anti-aliasing filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur anti-aliasing filter diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi anti-aliasing filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus anti-aliasing filter dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada anti-aliasing filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data anti-aliasing filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang anti-aliasing filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami anti-aliasing filter. Ruang subbab sebelumnya ("Penerapan anti-aliasing filter pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan anti-aliasing filter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil anti-aliasing filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada anti-aliasing filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami anti-aliasing filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dualitas: desain pengamat cermin desain kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian perbandingan pendekatan dalam memahami anti-aliasing filter. Pada akhir subbab, pembaca sanggup membedakan anti-aliasing filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami anti-aliasing filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan anti-aliasing filter dalam perbandingan pendekatan dalam memahami anti-aliasing filter</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah anti-aliasing filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — anti-aliasing filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami anti-aliasing filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks anti-aliasing filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada anti-aliasing filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami anti-aliasing filter yang memuat anti-aliasing filter: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada anti-aliasing filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada anti-aliasing filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada anti-aliasing filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami anti-aliasing filter. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai anti-aliasing filter") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada anti-aliasing filter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain Kalman tunak menyederhanakan implementasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian perbandingan pendekatan dalam memahami anti-aliasing filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil anti-aliasing filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam anti-aliasing filter dalam perbandingan pendekatan dalam memahami anti-aliasing filter</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah anti-aliasing filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — anti-aliasing filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami anti-aliasing filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks anti-aliasing filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada anti-aliasing filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami anti-aliasing filter yang memuat anti-aliasing filter: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada anti-aliasing filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada anti-aliasing filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada anti-aliasing filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami anti-aliasing filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan anti-aliasing filter") dan subbab berikutnya ("Sintesis sementara mengenai anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai anti-aliasing filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai anti-aliasing filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan anti-aliasing filter secara tepat dalam rangkaian perbandingan pendekatan dalam memahami anti-aliasing filter. Pada akhir subbab, pembaca sanggup membedakan anti-aliasing filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami anti-aliasing filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai anti-aliasing filter dalam perbandingan pendekatan dalam memahami anti-aliasing filter</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah anti-aliasing filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — anti-aliasing filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami anti-aliasing filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks anti-aliasing filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada anti-aliasing filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami anti-aliasing filter yang memuat anti-aliasing filter: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada anti-aliasing filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada anti-aliasing filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada anti-aliasing filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami anti-aliasing filter. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam anti-aliasing filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam anti-aliasing filter" sebagai bekal masuk; tanpa bekal itu, anti-aliasing filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami anti-aliasing filter untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aliasing". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Parameter penentu dan sensitivitasnya pada aliasing</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui bukti, data, dan contoh pendukung aliasing; Penerapan aliasing pada kasus nyata; Batas keabsahan dan kegagalan model aliasing; Salah tafsir yang lazim mengenai aliasing. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aliasing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aliasing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aliasing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada aliasing</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aliasing pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliasing sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — aliasing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aliasing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliasing diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliasing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliasing dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada aliasing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliasing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliasing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aliasing. Ruang subbab berikutnya ("Penerapan aliasing pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aliasing meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aliasing. Ke depan, hasilnya diteruskan ke "Penerapan aliasing pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliasing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aliasing pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aliasing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliasing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aliasing pada kasus nyata dalam parameter penentu dan sensitivitasnya pada aliasing</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliasing, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — aliasing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aliasing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliasing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliasing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aliasing yang memuat aliasing: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada aliasing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliasing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliasing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aliasing. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aliasing") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aliasing" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aliasing ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (filter Kalman optimal secara statistik untuk derau Gaussian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aliasing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliasing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada aliasing</li>
    <li>Pokok kegagalan model aliasing pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliasing sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — aliasing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aliasing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliasing diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliasing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliasing dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada aliasing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliasing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliasing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aliasing. Ruang subbab sebelumnya ("Penerapan aliasing pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aliasing pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliasing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aliasing. Pada akhir subbab, pembaca sanggup membedakan aliasing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aliasing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aliasing dalam parameter penentu dan sensitivitasnya pada aliasing</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliasing sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — aliasing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aliasing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliasing diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliasing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliasing dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada aliasing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliasing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliasing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aliasing. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aliasing") dan subbab berikutnya ("Pertanyaan terbuka terkait aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aliasing" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliasing sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aliasing rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aliasing. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem filter Kalman optimal secara statistik untuk derau Gaussian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aliasing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliasing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aliasing dalam parameter penentu dan sensitivitasnya pada aliasing</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliasing, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — aliasing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aliasing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliasing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliasing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aliasing yang memuat aliasing: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada aliasing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliasing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliasing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aliasing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aliasing" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aliasing untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang zero-order hold". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Sejarah perkembangan pemahaman tentang zero-order hold</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian zero-order hold dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar zero-order hold; Mekanisme zero-order hold langkah demi langkah; Bukti, data, dan contoh pendukung zero-order hold. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang zero-order hold sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian zero-order hold dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang zero-order hold. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok zero-order hold tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian zero-order hold dalam sejarah perkembangan pemahaman tentang zero-order hold</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang zero-order hold dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, zero-order hold meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang zero-order hold. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang zero-order hold. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai zero-order hold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang zero-order hold</li>
    <li>Pokok hubungan dasar zero-order hold pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah zero-order hold, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks zero-order hold.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada zero-order hold, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang zero-order hold yang memuat zero-order hold: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada zero-order hold baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada zero-order hold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada zero-order hold, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang zero-order hold. Ruang subbab sebelumnya ("Pengertian zero-order hold dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme zero-order hold langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian zero-order hold dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme zero-order hold langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada zero-order hold ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme zero-order hold langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang zero-order hold. Pada akhir subbab, pembaca sanggup membedakan zero-order hold dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang zero-order hold.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme zero-order hold langkah demi langkah dalam sejarah perkembangan pemahaman tentang zero-order hold</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — zero-order hold — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang zero-order hold. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang zero-order hold. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar zero-order hold") dan subbab berikutnya ("Bukti, data, dan contoh pendukung zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada zero-order hold rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang zero-order hold. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dualitas: desain pengamat cermin desain kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang zero-order hold. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai zero-order hold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang zero-order hold</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung zero-order hold pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: zero-order hold dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada zero-order hold bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal zero-order hold dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang zero-order hold diambil kasus yang memuat zero-order hold, lalu zero-order hold dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data zero-order hold dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga zero-order hold harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang zero-order hold. Ruang subbab sebelumnya ("Mekanisme zero-order hold langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme zero-order hold langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang zero-order hold dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang zero-order hold. Pada akhir subbab, pembaca sanggup membedakan zero-order hold dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang zero-order hold.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang zero-order hold</li>
    <li>Pokok kegagalan model zero-order hold pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah zero-order hold, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (zero-order hold) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang zero-order hold umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks zero-order hold.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada zero-order hold, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang zero-order hold yang memuat zero-order hold: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada zero-order hold baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada zero-order hold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada zero-order hold, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang zero-order hold. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung zero-order hold") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang zero-order hold. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai zero-order hold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan zero-order hold dalam sejarah perkembangan pemahaman tentang zero-order hold</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: zero-order hold dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada zero-order hold bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal zero-order hold dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang zero-order hold diambil kasus yang memuat zero-order hold, lalu zero-order hold dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data zero-order hold dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga zero-order hold harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang zero-order hold. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model zero-order hold") dan subbab berikutnya ("Sintesis sementara mengenai zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang zero-order hold dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada zero-order hold, kekeliruan khas pembaca adalah tertukar antara zero-order hold dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang zero-order hold. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai zero-order hold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai zero-order hold dalam sejarah perkembangan pemahaman tentang zero-order hold</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah zero-order hold, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks zero-order hold.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada zero-order hold, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang zero-order hold yang memuat zero-order hold: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada zero-order hold baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada zero-order hold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada zero-order hold, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang zero-order hold. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang zero-order hold untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami aliasing". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Perbandingan pendekatan dalam memahami aliasing</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian aliasing dan kedudukannya dalam bab ini; Mekanisme aliasing langkah demi langkah; Penerapan aliasing pada kasus nyata; Salah tafsir yang lazim mengenai aliasing. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami aliasing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aliasing dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aliasing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliasing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aliasing dalam perbandingan pendekatan dalam memahami aliasing</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliasing, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — aliasing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aliasing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliasing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliasing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aliasing yang memuat aliasing: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada aliasing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliasing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliasing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aliasing dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aliasing langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aliasing meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami aliasing. Ke depan, hasilnya diteruskan ke "Mekanisme aliasing langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aliasing langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aliasing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aliasing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aliasing langkah demi langkah dalam perbandingan pendekatan dalam memahami aliasing</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aliasing dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — aliasing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aliasing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aliasing bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aliasing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aliasing diambil kasus yang memuat aliasing, lalu aliasing dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aliasing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aliasing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aliasing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aliasing dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aliasing pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aliasing dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aliasing pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aliasing dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aliasing, kekeliruan khas pembaca adalah tertukar antara aliasing dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aliasing pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aliasing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aliasing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aliasing pada kasus nyata dalam perbandingan pendekatan dalam memahami aliasing</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliasing sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — aliasing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aliasing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliasing diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliasing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliasing dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada aliasing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliasing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliasing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aliasing. Ruang subbab sebelumnya ("Mekanisme aliasing langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aliasing langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliasing sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aliasing rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami aliasing. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dualitas: desain pengamat cermin desain kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aliasing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aliasing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aliasing dalam perbandingan pendekatan dalam memahami aliasing</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliasing sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — aliasing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aliasing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliasing diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliasing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliasing dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada aliasing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliasing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliasing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aliasing. Ruang subbab sebelumnya ("Penerapan aliasing pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aliasing pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliasing sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aliasing rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami aliasing. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aliasing. Pada akhir subbab, pembaca sanggup membedakan aliasing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aliasing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aliasing dalam perbandingan pendekatan dalam memahami aliasing</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliasing, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — aliasing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aliasing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliasing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliasing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aliasing yang memuat aliasing: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada aliasing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliasing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliasing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aliasing. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aliasing" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami aliasing untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aliasing ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui mekanisme nyquist criterion fs›2f_max langkah demi langkah; Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max; Salah tafsir yang lazim mengenai nyquist criterion fs›2f_max; Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme nyquist criterion fs›2f_max langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil nyquist criterion fs›2f_max dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme nyquist criterion fs›2f_max langkah demi langkah dalam perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — nyquist criterion fs›2f_max — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, nyquist criterion fs›2f_max meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada nyquist criterion fs›2f_max ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai nyquist criterion fs›2f_max — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max</li>
    <li>Pokok kegagalan model nyquist criterion fs›2f_max pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: nyquist criterion fs›2f_max dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (nyquist criterion fs›2f_max) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada nyquist criterion fs›2f_max bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal nyquist criterion fs›2f_max dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max diambil kasus yang memuat nyquist criterion fs›2f_max, lalu nyquist criterion fs›2f_max dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data nyquist criterion fs›2f_max dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga nyquist criterion fs›2f_max harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max. Ruang subbab sebelumnya ("Mekanisme nyquist criterion fs›2f_max langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme nyquist criterion fs›2f_max langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max. Pada akhir subbab, pembaca sanggup membedakan nyquist criterion fs›2f_max dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai nyquist criterion fs›2f_max dalam perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (nyquist criterion fs›2f_max) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada nyquist criterion fs›2f_max ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok nyquist criterion fs›2f_max tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max dalam perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: nyquist criterion fs›2f_max dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (nyquist criterion fs›2f_max) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada nyquist criterion fs›2f_max bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal nyquist criterion fs›2f_max dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max diambil kasus yang memuat nyquist criterion fs›2f_max, lalu nyquist criterion fs›2f_max dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data nyquist criterion fs›2f_max dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga nyquist criterion fs›2f_max harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai nyquist criterion fs›2f_max") dan subbab berikutnya ("Sintesis sementara mengenai nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai nyquist criterion fs›2f_max — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai nyquist criterion fs›2f_max dalam perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: nyquist criterion fs›2f_max dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada nyquist criterion fs›2f_max bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal nyquist criterion fs›2f_max dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max diambil kasus yang memuat nyquist criterion fs›2f_max, lalu nyquist criterion fs›2f_max dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data nyquist criterion fs›2f_max dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga nyquist criterion fs›2f_max harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan sampling frequency fs". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami nyquist criterion fs›2f_max dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Contoh penerapan gagasan sampling frequency fs</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian sampling frequency fs dan kedudukannya dalam bab ini; Mekanisme sampling frequency fs langkah demi langkah; Bukti, data, dan contoh pendukung sampling frequency fs; Penerapan sampling frequency fs pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan sampling frequency fs sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sampling frequency fs dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling frequency fs secara tepat dalam rangkaian contoh penerapan gagasan sampling frequency fs. Pada akhir subbab, pembaca sanggup membedakan sampling frequency fs dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan sampling frequency fs.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sampling frequency fs dalam contoh penerapan gagasan sampling frequency fs</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sampling frequency fs, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — sampling frequency fs — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan sampling frequency fs, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sampling frequency fs.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sampling frequency fs, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan sampling frequency fs yang memuat sampling frequency fs: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada sampling frequency fs baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sampling frequency fs diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sampling frequency fs, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan sampling frequency fs dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme sampling frequency fs langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sampling frequency fs meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan sampling frequency fs. Ke depan, hasilnya diteruskan ke "Mekanisme sampling frequency fs langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sampling frequency fs langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling frequency fs secara tepat dalam rangkaian contoh penerapan gagasan sampling frequency fs. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sampling frequency fs — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sampling frequency fs langkah demi langkah dalam contoh penerapan gagasan sampling frequency fs</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sampling frequency fs sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — sampling frequency fs — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan sampling frequency fs. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sampling frequency fs diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sampling frequency fs pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sampling frequency fs dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada sampling frequency fs, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sampling frequency fs yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sampling frequency fs dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan sampling frequency fs dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sampling frequency fs dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sampling frequency fs") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sampling frequency fs dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sampling frequency fs kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sampling frequency fs", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sampling frequency fs sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sampling frequency fs rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan sampling frequency fs. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sampling frequency fs</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling frequency fs secara tepat dalam rangkaian contoh penerapan gagasan sampling frequency fs. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sampling frequency fs dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan sampling frequency fs</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sampling frequency fs pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling frequency fs dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — sampling frequency fs — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan sampling frequency fs, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling frequency fs bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling frequency fs dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan sampling frequency fs diambil kasus yang memuat sampling frequency fs, lalu sampling frequency fs dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling frequency fs dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling frequency fs harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan sampling frequency fs dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sampling frequency fs langkah demi langkah") dan subbab berikutnya ("Penerapan sampling frequency fs pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sampling frequency fs langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sampling frequency fs kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sampling frequency fs pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan sampling frequency fs dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan sampling frequency fs pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling frequency fs secara tepat dalam rangkaian contoh penerapan gagasan sampling frequency fs. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sampling frequency fs — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sampling frequency fs pada kasus nyata dalam contoh penerapan gagasan sampling frequency fs</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sampling frequency fs sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (sampling frequency fs) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan sampling frequency fs umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sampling frequency fs diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sampling frequency fs pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sampling frequency fs dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada sampling frequency fs, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sampling frequency fs yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sampling frequency fs dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan sampling frequency fs. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sampling frequency fs") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sampling frequency fs") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sampling frequency fs" sebagai bekal masuk; tanpa bekal itu, sampling frequency fs kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sampling frequency fs", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sampling frequency fs sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sampling frequency fs rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan sampling frequency fs. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem filter Kalman optimal secara statistik untuk derau Gaussian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sampling frequency fs</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling frequency fs secara tepat dalam rangkaian contoh penerapan gagasan sampling frequency fs. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sampling frequency fs dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sampling frequency fs dalam contoh penerapan gagasan sampling frequency fs</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sampling frequency fs dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — sampling frequency fs — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan sampling frequency fs. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sampling frequency fs bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sampling frequency fs dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan sampling frequency fs diambil kasus yang memuat sampling frequency fs, lalu sampling frequency fs dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sampling frequency fs dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sampling frequency fs harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan sampling frequency fs. Ruang subbab sebelumnya ("Penerapan sampling frequency fs pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sampling frequency fs") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sampling frequency fs pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sampling frequency fs kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sampling frequency fs", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan sampling frequency fs dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sampling frequency fs</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sampling frequency fs secara tepat dalam rangkaian contoh penerapan gagasan sampling frequency fs. Pada akhir subbab, pembaca sanggup membedakan sampling frequency fs dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan sampling frequency fs.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sampling frequency fs dalam contoh penerapan gagasan sampling frequency fs</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sampling frequency fs, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (sampling frequency fs) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan sampling frequency fs umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sampling frequency fs.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sampling frequency fs, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan sampling frequency fs yang memuat sampling frequency fs: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada sampling frequency fs baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sampling frequency fs diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sampling frequency fs, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan sampling frequency fs dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sampling frequency fs") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sampling frequency fs" sebagai bekal masuk; tanpa bekal itu, sampling frequency fs kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan sampling frequency fs untuk dipakai pada bab berikutnya, "Keterkaitan aliasing dengan bahasan lain di buku ini". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sampling frequency fs ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain Kalman tunak menyederhanakan implementasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Keterkaitan aliasing dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian aliasing dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aliasing; Batas keabsahan dan kegagalan model aliasing; Sejarah singkat pemahaman tentang aliasing. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aliasing dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aliasing dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian keterkaitan aliasing dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aliasing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aliasing dalam keterkaitan aliasing dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aliasing dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — aliasing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aliasing dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aliasing bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aliasing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aliasing dengan bahasan lain di buku ini diambil kasus yang memuat aliasing, lalu aliasing dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aliasing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aliasing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aliasing dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aliasing meletakkan bekal bagi seluruh rangkaian keterkaitan aliasing dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan keterkaitan aliasing dengan bahasan lain di buku ini dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian keterkaitan aliasing dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliasing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan aliasing dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar aliasing pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliasing sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — aliasing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aliasing dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliasing diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliasing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliasing dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada aliasing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliasing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliasing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aliasing dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aliasing dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aliasing dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliasing sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aliasing rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aliasing dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian keterkaitan aliasing dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aliasing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan aliasing dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model aliasing pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliasing sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — aliasing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aliasing dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliasing diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliasing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliasing dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada aliasing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliasing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliasing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aliasing dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aliasing") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aliasing" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliasing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian keterkaitan aliasing dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aliasing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aliasing dalam keterkaitan aliasing dengan bahasan lain di buku ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliasing sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (aliasing) diurai lebih dulu, sebab kekeliruan pada keterkaitan aliasing dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliasing diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliasing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliasing dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada aliasing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliasing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliasing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aliasing dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aliasing") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aliasing" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliasing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian keterkaitan aliasing dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aliasing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aliasing dalam keterkaitan aliasing dengan bahasan lain di buku ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliasing sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (aliasing) diurai lebih dulu, sebab kekeliruan pada keterkaitan aliasing dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliasing diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliasing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliasing dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada aliasing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliasing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliasing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aliasing dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aliasing" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aliasing dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Mekanisme di balik nyquist criterion fs›2f_max". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliasing sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aliasing rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aliasing dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Mekanisme di balik nyquist criterion fs›2f_max</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini; Mekanisme nyquist criterion fs›2f_max langkah demi langkah; Penerapan nyquist criterion fs›2f_max pada kasus nyata; Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik nyquist criterion fs›2f_max sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian mekanisme di balik nyquist criterion fs›2f_max. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil nyquist criterion fs›2f_max dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian nyquist criterion fs›2f_max dalam mekanisme di balik nyquist criterion fs›2f_max</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (nyquist criterion fs›2f_max) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik nyquist criterion fs›2f_max umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik nyquist criterion fs›2f_max yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik nyquist criterion fs›2f_max. Ruang subbab berikutnya ("Mekanisme nyquist criterion fs›2f_max langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, nyquist criterion fs›2f_max meletakkan bekal bagi seluruh rangkaian mekanisme di balik nyquist criterion fs›2f_max. Ke depan, hasilnya diteruskan ke "Mekanisme nyquist criterion fs›2f_max langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme nyquist criterion fs›2f_max langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian mekanisme di balik nyquist criterion fs›2f_max. Pada akhir subbab, pembaca sanggup membedakan nyquist criterion fs›2f_max dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik nyquist criterion fs›2f_max.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme nyquist criterion fs›2f_max langkah demi langkah dalam mekanisme di balik nyquist criterion fs›2f_max</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik nyquist criterion fs›2f_max yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik nyquist criterion fs›2f_max dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan nyquist criterion fs›2f_max pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan nyquist criterion fs›2f_max pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada nyquist criterion fs›2f_max ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (filter Kalman optimal secara statistik untuk derau Gaussian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan nyquist criterion fs›2f_max pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian mekanisme di balik nyquist criterion fs›2f_max. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai nyquist criterion fs›2f_max — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan nyquist criterion fs›2f_max pada kasus nyata dalam mekanisme di balik nyquist criterion fs›2f_max</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik nyquist criterion fs›2f_max yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik nyquist criterion fs›2f_max. Ruang subbab sebelumnya ("Mekanisme nyquist criterion fs›2f_max langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme nyquist criterion fs›2f_max langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada nyquist criterion fs›2f_max ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dualitas: desain pengamat cermin desain kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian mekanisme di balik nyquist criterion fs›2f_max. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok nyquist criterion fs›2f_max tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik nyquist criterion fs›2f_max</li>
    <li>Pokok kegagalan model nyquist criterion fs›2f_max pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: nyquist criterion fs›2f_max dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (nyquist criterion fs›2f_max) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik nyquist criterion fs›2f_max umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada nyquist criterion fs›2f_max bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal nyquist criterion fs›2f_max dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik nyquist criterion fs›2f_max diambil kasus yang memuat nyquist criterion fs›2f_max, lalu nyquist criterion fs›2f_max dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data nyquist criterion fs›2f_max dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga nyquist criterion fs›2f_max harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik nyquist criterion fs›2f_max dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan nyquist criterion fs›2f_max pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan nyquist criterion fs›2f_max pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik nyquist criterion fs›2f_max dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian mekanisme di balik nyquist criterion fs›2f_max. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai nyquist criterion fs›2f_max — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai nyquist criterion fs›2f_max dalam mekanisme di balik nyquist criterion fs›2f_max</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik nyquist criterion fs›2f_max yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik nyquist criterion fs›2f_max dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik nyquist criterion fs›2f_max untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada nyquist criterion fs›2f_max ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dualitas: desain pengamat cermin desain kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max; Mekanisme nyquist criterion fs›2f_max langkah demi langkah; Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil nyquist criterion fs›2f_max dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian nyquist criterion fs›2f_max dalam parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: nyquist criterion fs›2f_max dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (nyquist criterion fs›2f_max) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada nyquist criterion fs›2f_max bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal nyquist criterion fs›2f_max dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max diambil kasus yang memuat nyquist criterion fs›2f_max, lalu nyquist criterion fs›2f_max dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data nyquist criterion fs›2f_max dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga nyquist criterion fs›2f_max harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, nyquist criterion fs›2f_max meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai nyquist criterion fs›2f_max — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max</li>
    <li>Pokok hubungan dasar nyquist criterion fs›2f_max pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah nyquist criterion fs›2f_max, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — nyquist criterion fs›2f_max — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks nyquist criterion fs›2f_max.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada nyquist criterion fs›2f_max, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max yang memuat nyquist criterion fs›2f_max: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada nyquist criterion fs›2f_max baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada nyquist criterion fs›2f_max diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada nyquist criterion fs›2f_max, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme nyquist criterion fs›2f_max langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian nyquist criterion fs›2f_max dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme nyquist criterion fs›2f_max langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada nyquist criterion fs›2f_max ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (filter Kalman optimal secara statistik untuk derau Gaussian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme nyquist criterion fs›2f_max langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil nyquist criterion fs›2f_max dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme nyquist criterion fs›2f_max langkah demi langkah dalam parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti nyquist criterion fs›2f_max sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur nyquist criterion fs›2f_max diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi nyquist criterion fs›2f_max pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus nyquist criterion fs›2f_max dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada nyquist criterion fs›2f_max, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data nyquist criterion fs›2f_max yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang nyquist criterion fs›2f_max dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max") dan subbab berikutnya ("Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil nyquist criterion fs›2f_max sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada nyquist criterion fs›2f_max rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai nyquist criterion fs›2f_max — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max</li>
    <li>Pokok kegagalan model nyquist criterion fs›2f_max pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti nyquist criterion fs›2f_max sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — nyquist criterion fs›2f_max — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur nyquist criterion fs›2f_max diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi nyquist criterion fs›2f_max pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus nyquist criterion fs›2f_max dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada nyquist criterion fs›2f_max, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data nyquist criterion fs›2f_max yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang nyquist criterion fs›2f_max dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme nyquist criterion fs›2f_max langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme nyquist criterion fs›2f_max langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil nyquist criterion fs›2f_max sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan nyquist criterion fs›2f_max secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok nyquist criterion fs›2f_max tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam nyquist criterion fs›2f_max dalam parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: nyquist criterion fs›2f_max dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — nyquist criterion fs›2f_max — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada nyquist criterion fs›2f_max bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal nyquist criterion fs›2f_max dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max diambil kasus yang memuat nyquist criterion fs›2f_max, lalu nyquist criterion fs›2f_max dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data nyquist criterion fs›2f_max dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga nyquist criterion fs›2f_max harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model nyquist criterion fs›2f_max" sebagai bekal masuk; tanpa bekal itu, nyquist criterion fs›2f_max kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max untuk dipakai pada bab berikutnya, "Pendalaman: aliasing". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada nyquist criterion fs›2f_max dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Pendalaman: aliasing</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian aliasing dan kedudukannya dalam bab ini; Mekanisme aliasing langkah demi langkah; Batas keabsahan dan kegagalan model aliasing; Salah tafsir yang lazim mengenai aliasing. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aliasing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aliasing dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian pendalaman: aliasing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aliasing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aliasing dalam pendalaman: aliasing</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliasing sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — aliasing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aliasing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliasing diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliasing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliasing dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada aliasing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliasing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliasing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aliasing. Ruang subbab berikutnya ("Mekanisme aliasing langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aliasing meletakkan bekal bagi seluruh rangkaian pendalaman: aliasing. Ke depan, hasilnya diteruskan ke "Mekanisme aliasing langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliasing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aliasing langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian pendalaman: aliasing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliasing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aliasing langkah demi langkah dalam pendalaman: aliasing</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aliasing sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (aliasing) diurai lebih dulu, sebab kekeliruan pada pendalaman: aliasing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aliasing diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aliasing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aliasing dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada aliasing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aliasing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aliasing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aliasing. Ruang subbab sebelumnya ("Pengertian aliasing dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aliasing dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aliasing sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aliasing rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: aliasing. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian pendalaman: aliasing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliasing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: aliasing</li>
    <li>Pokok kegagalan model aliasing pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aliasing dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — aliasing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aliasing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aliasing bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aliasing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aliasing diambil kasus yang memuat aliasing, lalu aliasing dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aliasing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aliasing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aliasing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aliasing langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aliasing langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: aliasing dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian pendalaman: aliasing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliasing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aliasing dalam pendalaman: aliasing</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliasing, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — aliasing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aliasing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliasing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliasing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aliasing yang memuat aliasing: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada aliasing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliasing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliasing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aliasing. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aliasing") dan subbab berikutnya ("Pertanyaan terbuka terkait aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aliasing" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aliasing ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dualitas: desain pengamat cermin desain kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian pendalaman: aliasing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliasing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aliasing dalam pendalaman: aliasing</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliasing, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (aliasing) diurai lebih dulu, sebab kekeliruan pada pendalaman: aliasing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliasing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliasing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aliasing yang memuat aliasing: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada aliasing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliasing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliasing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aliasing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aliasing") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aliasing" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian pendalaman: aliasing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aliasing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aliasing dalam pendalaman: aliasing</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliasing, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — aliasing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aliasing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliasing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliasing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aliasing yang memuat aliasing: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada aliasing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliasing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliasing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aliasing. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aliasing") dan subbab berikutnya ("Sintesis sementara mengenai aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aliasing" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aliasing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aliasing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aliasing secara tepat dalam rangkaian pendalaman: aliasing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aliasing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aliasing dalam pendalaman: aliasing</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aliasing, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — aliasing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aliasing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aliasing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aliasing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aliasing yang memuat aliasing: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada aliasing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aliasing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aliasing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aliasing. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aliasing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aliasing" sebagai bekal masuk; tanpa bekal itu, aliasing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aliasing untuk dipakai pada bab berikutnya, "Mekanisme di balik zero-order hold". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Mekanisme di balik zero-order hold</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar zero-order hold; Penerapan zero-order hold pada kasus nyata; Pertanyaan terbuka terkait zero-order hold; Teknik pengukuran yang terkait dengan zero-order hold. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik zero-order hold sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian mekanisme di balik zero-order hold. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok zero-order hold tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik zero-order hold</li>
    <li>Pokok hubungan dasar zero-order hold pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik zero-order hold dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan zero-order hold pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, zero-order hold meletakkan bekal bagi seluruh rangkaian mekanisme di balik zero-order hold. Ke depan, hasilnya diteruskan ke "Penerapan zero-order hold pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada zero-order hold rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik zero-order hold. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan zero-order hold pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian mekanisme di balik zero-order hold. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai zero-order hold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan zero-order hold pada kasus nyata dalam mekanisme di balik zero-order hold</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — zero-order hold — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik zero-order hold. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik zero-order hold. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar zero-order hold") dan subbab berikutnya ("Pertanyaan terbuka terkait zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada zero-order hold rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik zero-order hold. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian mekanisme di balik zero-order hold. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai zero-order hold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait zero-order hold dalam mekanisme di balik zero-order hold</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah zero-order hold, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks zero-order hold.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada zero-order hold, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik zero-order hold yang memuat zero-order hold: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada zero-order hold baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada zero-order hold diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada zero-order hold, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik zero-order hold. Ruang subbab sebelumnya ("Penerapan zero-order hold pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan zero-order hold pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian mekanisme di balik zero-order hold. Pada akhir subbab, pembaca sanggup membedakan zero-order hold dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik zero-order hold.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan zero-order hold dalam mekanisme di balik zero-order hold</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: zero-order hold dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — zero-order hold — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik zero-order hold. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada zero-order hold bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal zero-order hold dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik zero-order hold diambil kasus yang memuat zero-order hold, lalu zero-order hold dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data zero-order hold dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga zero-order hold harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik zero-order hold. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait zero-order hold") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam zero-order hold", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik zero-order hold dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada zero-order hold, kekeliruan khas pembaca adalah tertukar antara zero-order hold dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam zero-order hold</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan zero-order hold secara tepat dalam rangkaian mekanisme di balik zero-order hold. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai zero-order hold — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam zero-order hold dalam mekanisme di balik zero-order hold</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti zero-order hold sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — zero-order hold — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik zero-order hold, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur zero-order hold diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi zero-order hold pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus zero-order hold dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada zero-order hold, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data zero-order hold yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang zero-order hold dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik zero-order hold. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan zero-order hold") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan zero-order hold" sebagai bekal masuk; tanpa bekal itu, zero-order hold kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik zero-order hold untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil zero-order hold sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sampling dan Aliasing: Nyquist Sampling Theorem" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Kendali Digital, Estimasi, dan Filter Kalman. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sampling dan Aliasing: Nyquist Sampling Theorem dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
