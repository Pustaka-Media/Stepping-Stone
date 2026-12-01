<h1>Simulasi Antena: HFSS dan CST</h1>

<h2>Daftar Bab Buku 26</h2>

<p><strong>Batas Cakupan:</strong> HFSS (Ansys); CST (Dassault); S-parameter simulation; radiation pattern; optimization; aplikasi di desain antena. TIDAK membahas antena theory (di rumpun Medan Elektromagnetik dan Gelombang (Rangkaian Listrik dan Elektromagnetik))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem metode elemen hingga bekerja di kawasan frekuensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: simulasi Antena: HFSS dan CST untuk dipakai pada bab berikutnya, "Teknik analisis terkait CST (Dassault)". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Teknik analisis terkait CST (Dassault)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar CST (Dassault); Mekanisme CST (Dassault) langkah demi langkah; Penerapan CST (Dassault) pada kasus nyata; Salah tafsir yang lazim mengenai CST (Dassault). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait CST (Dassault) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar CST (Dassault)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CST (Dassault) secara tepat dalam rangkaian teknik analisis terkait CST (Dassault). Pada akhir subbab, pembaca sanggup membedakan CST (Dassault) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait CST (Dassault).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait CST (Dassault)</li>
    <li>Pokok hubungan dasar CST (Dassault) pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CST (Dassault) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — CST (Dassault) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait CST (Dassault). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CST (Dassault) bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CST (Dassault) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait CST (Dassault) diambil kasus yang memuat CST (Dassault), lalu CST (Dassault) dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CST (Dassault) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CST (Dassault) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait CST (Dassault) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme CST (Dassault) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, CST (Dassault) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait CST (Dassault). Ke depan, hasilnya diteruskan ke "Mekanisme CST (Dassault) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan teknik analisis terkait CST (Dassault) dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CST (Dassault), kekeliruan khas pembaca adalah tertukar antara CST (Dassault) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme CST (Dassault) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CST (Dassault) secara tepat dalam rangkaian teknik analisis terkait CST (Dassault). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CST (Dassault) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme CST (Dassault) langkah demi langkah dalam teknik analisis terkait CST (Dassault)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CST (Dassault) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — CST (Dassault) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait CST (Dassault). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CST (Dassault) diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CST (Dassault) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CST (Dassault) dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada CST (Dassault), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CST (Dassault) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CST (Dassault) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait CST (Dassault). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar CST (Dassault)") dan subbab berikutnya ("Penerapan CST (Dassault) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar CST (Dassault)" sebagai bekal masuk; tanpa bekal itu, CST (Dassault) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan CST (Dassault) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CST (Dassault) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada CST (Dassault) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait CST (Dassault). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SPICE menganalisis DC, AC, dan transien rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan CST (Dassault) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CST (Dassault) secara tepat dalam rangkaian teknik analisis terkait CST (Dassault). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CST (Dassault) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan CST (Dassault) pada kasus nyata dalam teknik analisis terkait CST (Dassault)</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CST (Dassault), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — CST (Dassault) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait CST (Dassault). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CST (Dassault).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CST (Dassault), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait CST (Dassault) yang memuat CST (Dassault): diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada CST (Dassault) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CST (Dassault) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CST (Dassault), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait CST (Dassault) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme CST (Dassault) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai CST (Dassault)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme CST (Dassault) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, CST (Dassault) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai CST (Dassault)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada CST (Dassault) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kepadatan mesh menentukan akurasi dan waktu komputasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai CST (Dassault)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CST (Dassault) secara tepat dalam rangkaian teknik analisis terkait CST (Dassault). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CST (Dassault) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai CST (Dassault) dalam teknik analisis terkait CST (Dassault)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CST (Dassault), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — CST (Dassault) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait CST (Dassault). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CST (Dassault).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CST (Dassault), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait CST (Dassault) yang memuat CST (Dassault): diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada CST (Dassault) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CST (Dassault) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CST (Dassault), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait CST (Dassault). Ruang subbab sebelumnya ("Penerapan CST (Dassault) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan CST (Dassault)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan CST (Dassault) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, CST (Dassault) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan CST (Dassault)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada CST (Dassault) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SPICE menganalisis DC, AC, dan transien rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan CST (Dassault)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CST (Dassault) secara tepat dalam rangkaian teknik analisis terkait CST (Dassault). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CST (Dassault) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan CST (Dassault) dalam teknik analisis terkait CST (Dassault)</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CST (Dassault) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — CST (Dassault) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait CST (Dassault), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CST (Dassault) diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CST (Dassault) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CST (Dassault) dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada CST (Dassault), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CST (Dassault) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CST (Dassault) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait CST (Dassault). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai CST (Dassault)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam CST (Dassault)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai CST (Dassault)" sebagai bekal masuk; tanpa bekal itu, CST (Dassault) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam CST (Dassault)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CST (Dassault) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada CST (Dassault) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait CST (Dassault). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem metode elemen hingga bekerja di kawasan frekuensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam CST (Dassault)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CST (Dassault) secara tepat dalam rangkaian teknik analisis terkait CST (Dassault). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai CST (Dassault) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam CST (Dassault) dalam teknik analisis terkait CST (Dassault)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CST (Dassault) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — CST (Dassault) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait CST (Dassault), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CST (Dassault) bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CST (Dassault) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait CST (Dassault) diambil kasus yang memuat CST (Dassault), lalu CST (Dassault) dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CST (Dassault) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CST (Dassault) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait CST (Dassault). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan CST (Dassault)") dan subbab berikutnya ("Sintesis sementara mengenai CST (Dassault)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan CST (Dassault)" sebagai bekal masuk; tanpa bekal itu, CST (Dassault) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai CST (Dassault)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan teknik analisis terkait CST (Dassault) dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai CST (Dassault)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CST (Dassault) secara tepat dalam rangkaian teknik analisis terkait CST (Dassault). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai CST (Dassault) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai CST (Dassault) dalam teknik analisis terkait CST (Dassault)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CST (Dassault), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — CST (Dassault) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait CST (Dassault). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CST (Dassault).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CST (Dassault), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait CST (Dassault) yang memuat CST (Dassault): diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada CST (Dassault) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CST (Dassault) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CST (Dassault), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait CST (Dassault). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam CST (Dassault)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam CST (Dassault)" sebagai bekal masuk; tanpa bekal itu, CST (Dassault) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait CST (Dassault) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai HFSS (Ansys)". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Bukti dan data mengenai HFSS (Ansys)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui batas keabsahan dan kegagalan model HFSS (Ansys); Pertanyaan terbuka terkait HFSS (Ansys); Sejarah singkat pemahaman tentang HFSS (Ansys); Perbandingan dengan pendekatan lain dalam HFSS (Ansys). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai HFSS (Ansys) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian bukti dan data mengenai HFSS (Ansys). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok HFSS (Ansys) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai HFSS (Ansys)</li>
    <li>Pokok kegagalan model HFSS (Ansys) pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah HFSS (Ansys), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — HFSS (Ansys) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai HFSS (Ansys), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks HFSS (Ansys).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada HFSS (Ansys), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai HFSS (Ansys) yang memuat HFSS (Ansys): diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada HFSS (Ansys) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada HFSS (Ansys) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada HFSS (Ansys), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai HFSS (Ansys) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Pertanyaan terbuka terkait HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, HFSS (Ansys) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai HFSS (Ansys). Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian bukti dan data mengenai HFSS (Ansys). Pada akhir subbab, pembaca sanggup membedakan HFSS (Ansys) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai HFSS (Ansys).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait HFSS (Ansys) dalam bukti dan data mengenai HFSS (Ansys)</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah HFSS (Ansys), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Pembaca dikenalkan pada kosakata pokoknya — HFSS (Ansys) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai HFSS (Ansys), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks HFSS (Ansys).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada HFSS (Ansys), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai HFSS (Ansys) yang memuat HFSS (Ansys): diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada HFSS (Ansys) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada HFSS (Ansys) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada HFSS (Ansys), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai HFSS (Ansys). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model HFSS (Ansys)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian bukti dan data mengenai HFSS (Ansys). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok HFSS (Ansys) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang HFSS (Ansys) dalam bukti dan data mengenai HFSS (Ansys)</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: HFSS (Ansys) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada HFSS (Ansys) bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal HFSS (Ansys) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai HFSS (Ansys) diambil kasus yang memuat HFSS (Ansys), lalu HFSS (Ansys) dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data HFSS (Ansys) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga HFSS (Ansys) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai HFSS (Ansys) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait HFSS (Ansys)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai HFSS (Ansys) dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian bukti dan data mengenai HFSS (Ansys). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil HFSS (Ansys) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam HFSS (Ansys) dalam bukti dan data mengenai HFSS (Ansys)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: HFSS (Ansys) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada HFSS (Ansys) bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal HFSS (Ansys) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai HFSS (Ansys) diambil kasus yang memuat HFSS (Ansys), lalu HFSS (Ansys) dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data HFSS (Ansys) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga HFSS (Ansys) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai HFSS (Ansys). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang HFSS (Ansys)") dan subbab berikutnya ("Sintesis sementara mengenai HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai HFSS (Ansys) dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian bukti dan data mengenai HFSS (Ansys). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok HFSS (Ansys) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai HFSS (Ansys) dalam bukti dan data mengenai HFSS (Ansys)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti HFSS (Ansys) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (HFSS (Ansys)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai HFSS (Ansys) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur HFSS (Ansys) diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi HFSS (Ansys) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus HFSS (Ansys) dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada HFSS (Ansys), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data HFSS (Ansys) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang HFSS (Ansys) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai HFSS (Ansys). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai HFSS (Ansys) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan HFSS (Ansys)". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil HFSS (Ansys) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Contoh penerapan gagasan HFSS (Ansys)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar HFSS (Ansys); Penerapan HFSS (Ansys) pada kasus nyata; Batas keabsahan dan kegagalan model HFSS (Ansys); Sejarah singkat pemahaman tentang HFSS (Ansys). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan HFSS (Ansys) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian contoh penerapan gagasan HFSS (Ansys). Pada akhir subbab, pembaca sanggup membedakan HFSS (Ansys) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan HFSS (Ansys).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan HFSS (Ansys)</li>
    <li>Pokok hubungan dasar HFSS (Ansys) pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti HFSS (Ansys) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (HFSS (Ansys)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan HFSS (Ansys) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur HFSS (Ansys) diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi HFSS (Ansys) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus HFSS (Ansys) dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada HFSS (Ansys), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data HFSS (Ansys) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang HFSS (Ansys) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan HFSS (Ansys). Ruang subbab berikutnya ("Penerapan HFSS (Ansys) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, HFSS (Ansys) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan HFSS (Ansys). Ke depan, hasilnya diteruskan ke "Penerapan HFSS (Ansys) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil HFSS (Ansys) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada HFSS (Ansys) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan HFSS (Ansys). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem metode elemen hingga bekerja di kawasan frekuensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan HFSS (Ansys) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian contoh penerapan gagasan HFSS (Ansys). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai HFSS (Ansys) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan HFSS (Ansys) pada kasus nyata dalam contoh penerapan gagasan HFSS (Ansys)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: HFSS (Ansys) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada HFSS (Ansys) bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal HFSS (Ansys) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan HFSS (Ansys) diambil kasus yang memuat HFSS (Ansys), lalu HFSS (Ansys) dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data HFSS (Ansys) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga HFSS (Ansys) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan HFSS (Ansys) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar HFSS (Ansys)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan HFSS (Ansys) dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada HFSS (Ansys), kekeliruan khas pembaca adalah tertukar antara HFSS (Ansys) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian contoh penerapan gagasan HFSS (Ansys). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai HFSS (Ansys) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan HFSS (Ansys)</li>
    <li>Pokok kegagalan model HFSS (Ansys) pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah HFSS (Ansys), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks HFSS (Ansys).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada HFSS (Ansys), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan HFSS (Ansys) yang memuat HFSS (Ansys): diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada HFSS (Ansys) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada HFSS (Ansys) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada HFSS (Ansys), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan HFSS (Ansys). Ruang subbab sebelumnya ("Penerapan HFSS (Ansys) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan HFSS (Ansys) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian contoh penerapan gagasan HFSS (Ansys). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai HFSS (Ansys) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang HFSS (Ansys) dalam contoh penerapan gagasan HFSS (Ansys)</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti HFSS (Ansys) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (HFSS (Ansys)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan HFSS (Ansys) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur HFSS (Ansys) diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi HFSS (Ansys) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus HFSS (Ansys) dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada HFSS (Ansys), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data HFSS (Ansys) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang HFSS (Ansys) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan HFSS (Ansys). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model HFSS (Ansys)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil HFSS (Ansys) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian contoh penerapan gagasan HFSS (Ansys). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai HFSS (Ansys) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan HFSS (Ansys) dalam contoh penerapan gagasan HFSS (Ansys)</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti HFSS (Ansys) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — HFSS (Ansys) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan HFSS (Ansys), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur HFSS (Ansys) diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi HFSS (Ansys) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus HFSS (Ansys) dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada HFSS (Ansys), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data HFSS (Ansys) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang HFSS (Ansys) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan HFSS (Ansys). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang HFSS (Ansys)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil HFSS (Ansys) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada HFSS (Ansys) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan HFSS (Ansys). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kepadatan mesh menentukan akurasi dan waktu komputasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian contoh penerapan gagasan HFSS (Ansys). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil HFSS (Ansys) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam HFSS (Ansys) dalam contoh penerapan gagasan HFSS (Ansys)</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah HFSS (Ansys), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks HFSS (Ansys).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada HFSS (Ansys), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan HFSS (Ansys) yang memuat HFSS (Ansys): diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada HFSS (Ansys) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada HFSS (Ansys) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada HFSS (Ansys), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan HFSS (Ansys) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan HFSS (Ansys)") dan subbab berikutnya ("Sintesis sementara mengenai HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian contoh penerapan gagasan HFSS (Ansys). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil HFSS (Ansys) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai HFSS (Ansys) dalam contoh penerapan gagasan HFSS (Ansys)</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah HFSS (Ansys), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks HFSS (Ansys).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada HFSS (Ansys), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan HFSS (Ansys) yang memuat HFSS (Ansys): diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada HFSS (Ansys) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada HFSS (Ansys) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada HFSS (Ansys), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan HFSS (Ansys). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan HFSS (Ansys) untuk dipakai pada bab berikutnya, "Keterkaitan s-parameter simulation dengan bahasan lain di buku ini". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Keterkaitan s-parameter simulation dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar s-parameter simulation; Mekanisme s-parameter simulation langkah demi langkah; Penerapan s-parameter simulation pada kasus nyata; Sejarah singkat pemahaman tentang s-parameter simulation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan s-parameter simulation dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar s-parameter simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan s-parameter simulation secara tepat dalam rangkaian keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai s-parameter simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar s-parameter simulation pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: s-parameter simulation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — s-parameter simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada s-parameter simulation bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal s-parameter simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan s-parameter simulation dengan bahasan lain di buku ini diambil kasus yang memuat s-parameter simulation, lalu s-parameter simulation dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data s-parameter simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga s-parameter simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan s-parameter simulation dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme s-parameter simulation langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, s-parameter simulation meletakkan bekal bagi seluruh rangkaian keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme s-parameter simulation langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan keterkaitan s-parameter simulation dengan bahasan lain di buku ini dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada s-parameter simulation, kekeliruan khas pembaca adalah tertukar antara s-parameter simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme s-parameter simulation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan s-parameter simulation secara tepat dalam rangkaian keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil s-parameter simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme s-parameter simulation langkah demi langkah dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: s-parameter simulation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Unsur istilah yang menyusunnya (s-parameter simulation) diurai lebih dulu, sebab kekeliruan pada keterkaitan s-parameter simulation dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada s-parameter simulation bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal s-parameter simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan s-parameter simulation dengan bahasan lain di buku ini diambil kasus yang memuat s-parameter simulation, lalu s-parameter simulation dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data s-parameter simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga s-parameter simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar s-parameter simulation") dan subbab berikutnya ("Penerapan s-parameter simulation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar s-parameter simulation" sebagai bekal masuk; tanpa bekal itu, s-parameter simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan s-parameter simulation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan keterkaitan s-parameter simulation dengan bahasan lain di buku ini dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada s-parameter simulation, kekeliruan khas pembaca adalah tertukar antara s-parameter simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan s-parameter simulation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan s-parameter simulation secara tepat dalam rangkaian keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil s-parameter simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan s-parameter simulation pada kasus nyata dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: s-parameter simulation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — s-parameter simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan s-parameter simulation dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada s-parameter simulation bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal s-parameter simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan s-parameter simulation dengan bahasan lain di buku ini diambil kasus yang memuat s-parameter simulation, lalu s-parameter simulation dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data s-parameter simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga s-parameter simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme s-parameter simulation langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang s-parameter simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme s-parameter simulation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, s-parameter simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang s-parameter simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan keterkaitan s-parameter simulation dengan bahasan lain di buku ini dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada s-parameter simulation, kekeliruan khas pembaca adalah tertukar antara s-parameter simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang s-parameter simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan s-parameter simulation secara tepat dalam rangkaian keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan s-parameter simulation dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang s-parameter simulation dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah s-parameter simulation, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (s-parameter simulation) diurai lebih dulu, sebab kekeliruan pada keterkaitan s-parameter simulation dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks s-parameter simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada s-parameter simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan s-parameter simulation dengan bahasan lain di buku ini yang memuat s-parameter simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada s-parameter simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada s-parameter simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada s-parameter simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan s-parameter simulation dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan s-parameter simulation pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan s-parameter simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan s-parameter simulation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, s-parameter simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan s-parameter simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan s-parameter simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan s-parameter simulation secara tepat dalam rangkaian keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai s-parameter simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan s-parameter simulation dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: s-parameter simulation dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — s-parameter simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada s-parameter simulation bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal s-parameter simulation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan s-parameter simulation dengan bahasan lain di buku ini diambil kasus yang memuat s-parameter simulation, lalu s-parameter simulation dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data s-parameter simulation dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga s-parameter simulation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang s-parameter simulation") dan subbab berikutnya ("Sintesis sementara mengenai s-parameter simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang s-parameter simulation" sebagai bekal masuk; tanpa bekal itu, s-parameter simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai s-parameter simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan keterkaitan s-parameter simulation dengan bahasan lain di buku ini dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada s-parameter simulation, kekeliruan khas pembaca adalah tertukar antara s-parameter simulation dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai s-parameter simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan s-parameter simulation secara tepat dalam rangkaian keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil s-parameter simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai s-parameter simulation dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti s-parameter simulation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Unsur istilah yang menyusunnya (s-parameter simulation) diurai lebih dulu, sebab kekeliruan pada keterkaitan s-parameter simulation dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur s-parameter simulation diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi s-parameter simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus s-parameter simulation dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada s-parameter simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data s-parameter simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang s-parameter simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan s-parameter simulation dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan s-parameter simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan s-parameter simulation" sebagai bekal masuk; tanpa bekal itu, s-parameter simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan s-parameter simulation dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami optimization". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil s-parameter simulation sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Perbandingan pendekatan dalam memahami optimization</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian optimization dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar optimization; Batas keabsahan dan kegagalan model optimization; Salah tafsir yang lazim mengenai optimization. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami optimization sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian optimization dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian perbandingan pendekatan dalam memahami optimization. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai optimization — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian optimization dalam perbandingan pendekatan dalam memahami optimization</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimization, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — optimization — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami optimization. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimization.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimization, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami optimization yang memuat optimization: diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada optimization baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimization diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimization, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami optimization. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, optimization meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami optimization. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian perbandingan pendekatan dalam memahami optimization. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai optimization — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami optimization</li>
    <li>Pokok hubungan dasar optimization pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimization, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — optimization — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami optimization. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimization.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimization, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami optimization yang memuat optimization: diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada optimization baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimization diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimization, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami optimization dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian optimization dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian optimization dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada optimization ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kepadatan mesh menentukan akurasi dan waktu komputasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian perbandingan pendekatan dalam memahami optimization. Pada akhir subbab, pembaca sanggup membedakan optimization dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami optimization.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami optimization</li>
    <li>Pokok kegagalan model optimization pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimization, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — optimization — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami optimization. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimization.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimization, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami optimization yang memuat optimization: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada optimization baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimization diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimization, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami optimization. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar optimization") dan subbab berikutnya ("Salah tafsir yang lazim mengenai optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian perbandingan pendekatan dalam memahami optimization. Pada akhir subbab, pembaca sanggup membedakan optimization dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami optimization.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai optimization dalam perbandingan pendekatan dalam memahami optimization</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimization, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — optimization — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami optimization, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimization.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimization, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami optimization yang memuat optimization: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada optimization baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimization diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimization, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami optimization dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model optimization") dan subbab berikutnya ("Pertanyaan terbuka terkait optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada optimization ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kopling FDTD-SPICE menangani elemen nonlinear); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian perbandingan pendekatan dalam memahami optimization. Pada akhir subbab, pembaca sanggup membedakan optimization dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami optimization.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait optimization dalam perbandingan pendekatan dalam memahami optimization</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimization sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — optimization — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami optimization. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimization diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimization pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimization dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada optimization, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimization yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimization dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami optimization dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai optimization") dan subbab berikutnya ("Sejarah singkat pemahaman tentang optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimization sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian perbandingan pendekatan dalam memahami optimization. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimization dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang optimization dalam perbandingan pendekatan dalam memahami optimization</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimization dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — optimization — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami optimization. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimization bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimization dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami optimization diambil kasus yang memuat optimization, lalu optimization dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimization dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimization harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami optimization. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait optimization") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami optimization dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian perbandingan pendekatan dalam memahami optimization. Pada akhir subbab, pembaca sanggup membedakan optimization dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami optimization.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan optimization dalam perbandingan pendekatan dalam memahami optimization</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimization dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — optimization — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami optimization. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimization bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimization dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami optimization diambil kasus yang memuat optimization, lalu optimization dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimization dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimization harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami optimization dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami optimization untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan radiation pattern". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami optimization dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada optimization, kekeliruan khas pembaca adalah tertukar antara optimization dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Contoh penerapan gagasan radiation pattern</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar radiation pattern; Penerapan radiation pattern pada kasus nyata; Batas keabsahan dan kegagalan model radiation pattern; Sejarah singkat pemahaman tentang radiation pattern. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan radiation pattern sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar radiation pattern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan radiation pattern secara tepat dalam rangkaian contoh penerapan gagasan radiation pattern. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok radiation pattern tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan radiation pattern</li>
    <li>Pokok hubungan dasar radiation pattern pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: radiation pattern dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — radiation pattern — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan radiation pattern, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada radiation pattern bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal radiation pattern dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan radiation pattern diambil kasus yang memuat radiation pattern, lalu radiation pattern dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data radiation pattern dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga radiation pattern harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan radiation pattern. Ruang subbab berikutnya ("Penerapan radiation pattern pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, radiation pattern meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan radiation pattern. Ke depan, hasilnya diteruskan ke "Penerapan radiation pattern pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan radiation pattern dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada radiation pattern, kekeliruan khas pembaca adalah tertukar antara radiation pattern dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan radiation pattern pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan radiation pattern secara tepat dalam rangkaian contoh penerapan gagasan radiation pattern. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok radiation pattern tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan radiation pattern pada kasus nyata dalam contoh penerapan gagasan radiation pattern</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti radiation pattern sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (radiation pattern) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan radiation pattern umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur radiation pattern diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi radiation pattern pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus radiation pattern dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada radiation pattern, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data radiation pattern yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang radiation pattern dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan radiation pattern. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar radiation pattern") dan subbab berikutnya ("Batas keabsahan dan kegagalan model radiation pattern") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar radiation pattern" sebagai bekal masuk; tanpa bekal itu, radiation pattern kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model radiation pattern", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil radiation pattern sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada radiation pattern rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan radiation pattern. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kopling FDTD-SPICE menangani elemen nonlinear, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model radiation pattern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan radiation pattern secara tepat dalam rangkaian contoh penerapan gagasan radiation pattern. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai radiation pattern — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan radiation pattern</li>
    <li>Pokok kegagalan model radiation pattern pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah radiation pattern, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Unsur istilah yang menyusunnya (radiation pattern) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan radiation pattern umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks radiation pattern.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada radiation pattern, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan radiation pattern yang memuat radiation pattern: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada radiation pattern baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada radiation pattern diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada radiation pattern, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan radiation pattern. Ruang subbab sebelumnya ("Penerapan radiation pattern pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang radiation pattern") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan radiation pattern pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, radiation pattern kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang radiation pattern", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang radiation pattern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan radiation pattern secara tepat dalam rangkaian contoh penerapan gagasan radiation pattern. Pada akhir subbab, pembaca sanggup membedakan radiation pattern dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan radiation pattern.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang radiation pattern dalam contoh penerapan gagasan radiation pattern</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: radiation pattern dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — radiation pattern — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan radiation pattern. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada radiation pattern bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal radiation pattern dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan radiation pattern diambil kasus yang memuat radiation pattern, lalu radiation pattern dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data radiation pattern dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga radiation pattern harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan radiation pattern. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model radiation pattern") dan subbab berikutnya ("Sintesis sementara mengenai radiation pattern") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model radiation pattern" sebagai bekal masuk; tanpa bekal itu, radiation pattern kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai radiation pattern", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan radiation pattern dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai radiation pattern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan radiation pattern secara tepat dalam rangkaian contoh penerapan gagasan radiation pattern. Pada akhir subbab, pembaca sanggup membedakan radiation pattern dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan radiation pattern.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai radiation pattern dalam contoh penerapan gagasan radiation pattern</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah radiation pattern, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — radiation pattern — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan radiation pattern. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks radiation pattern.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada radiation pattern, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan radiation pattern yang memuat radiation pattern: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada radiation pattern baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada radiation pattern diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada radiation pattern, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan radiation pattern dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang radiation pattern") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang radiation pattern" sebagai bekal masuk; tanpa bekal itu, radiation pattern kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan radiation pattern untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada HFSS (Ansys)". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Besaran dan hubungan kunci pada HFSS (Ansys)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian HFSS (Ansys) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar HFSS (Ansys); Penerapan HFSS (Ansys) pada kasus nyata; Batas keabsahan dan kegagalan model HFSS (Ansys). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada HFSS (Ansys) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian HFSS (Ansys) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian besaran dan hubungan kunci pada HFSS (Ansys). Pada akhir subbab, pembaca sanggup membedakan HFSS (Ansys) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada HFSS (Ansys).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian HFSS (Ansys) dalam besaran dan hubungan kunci pada HFSS (Ansys)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti HFSS (Ansys) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur HFSS (Ansys) diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi HFSS (Ansys) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus HFSS (Ansys) dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada HFSS (Ansys), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data HFSS (Ansys) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang HFSS (Ansys) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada HFSS (Ansys). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, HFSS (Ansys) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada HFSS (Ansys). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil HFSS (Ansys) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian besaran dan hubungan kunci pada HFSS (Ansys). Pada akhir subbab, pembaca sanggup membedakan HFSS (Ansys) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada HFSS (Ansys).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada HFSS (Ansys)</li>
    <li>Pokok hubungan dasar HFSS (Ansys) pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah HFSS (Ansys), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks HFSS (Ansys).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada HFSS (Ansys), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada HFSS (Ansys) yang memuat HFSS (Ansys): diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada HFSS (Ansys) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada HFSS (Ansys) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada HFSS (Ansys), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada HFSS (Ansys) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian HFSS (Ansys) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan HFSS (Ansys) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian HFSS (Ansys) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan HFSS (Ansys) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada HFSS (Ansys) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (metode elemen hingga bekerja di kawasan frekuensi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan HFSS (Ansys) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian besaran dan hubungan kunci pada HFSS (Ansys). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai HFSS (Ansys) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan HFSS (Ansys) pada kasus nyata dalam besaran dan hubungan kunci pada HFSS (Ansys)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: HFSS (Ansys) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — HFSS (Ansys) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada HFSS (Ansys), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada HFSS (Ansys) bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal HFSS (Ansys) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada HFSS (Ansys) diambil kasus yang memuat HFSS (Ansys), lalu HFSS (Ansys) dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data HFSS (Ansys) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga HFSS (Ansys) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada HFSS (Ansys). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar HFSS (Ansys)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada HFSS (Ansys) dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada HFSS (Ansys), kekeliruan khas pembaca adalah tertukar antara HFSS (Ansys) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian besaran dan hubungan kunci pada HFSS (Ansys). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai HFSS (Ansys) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada HFSS (Ansys)</li>
    <li>Pokok kegagalan model HFSS (Ansys) pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah HFSS (Ansys), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks HFSS (Ansys).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada HFSS (Ansys), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada HFSS (Ansys) yang memuat HFSS (Ansys): diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada HFSS (Ansys) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada HFSS (Ansys) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada HFSS (Ansys), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada HFSS (Ansys). Ruang subbab sebelumnya ("Penerapan HFSS (Ansys) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan HFSS (Ansys) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian besaran dan hubungan kunci pada HFSS (Ansys). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok HFSS (Ansys) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan HFSS (Ansys) dalam besaran dan hubungan kunci pada HFSS (Ansys)</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: HFSS (Ansys) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — HFSS (Ansys) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada HFSS (Ansys), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada HFSS (Ansys) bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal HFSS (Ansys) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada HFSS (Ansys) diambil kasus yang memuat HFSS (Ansys), lalu HFSS (Ansys) dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data HFSS (Ansys) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga HFSS (Ansys) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada HFSS (Ansys) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model HFSS (Ansys)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada HFSS (Ansys) dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada HFSS (Ansys), kekeliruan khas pembaca adalah tertukar antara HFSS (Ansys) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian besaran dan hubungan kunci pada HFSS (Ansys). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok HFSS (Ansys) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam HFSS (Ansys) dalam besaran dan hubungan kunci pada HFSS (Ansys)</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah HFSS (Ansys), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — HFSS (Ansys) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada HFSS (Ansys), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks HFSS (Ansys).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada HFSS (Ansys), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada HFSS (Ansys) yang memuat HFSS (Ansys): diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada HFSS (Ansys) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada HFSS (Ansys) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada HFSS (Ansys), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada HFSS (Ansys). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada HFSS (Ansys) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada optimization". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Besaran dan hubungan kunci pada optimization</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian optimization dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar optimization; Mekanisme optimization langkah demi langkah; Pertanyaan terbuka terkait optimization. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada optimization sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian optimization dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian besaran dan hubungan kunci pada optimization. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai optimization — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian optimization dalam besaran dan hubungan kunci pada optimization</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimization, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — optimization — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada optimization, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimization.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimization, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada optimization yang memuat optimization: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada optimization baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimization diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimization, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada optimization. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, optimization meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada optimization. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian besaran dan hubungan kunci pada optimization. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimization dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada optimization</li>
    <li>Pokok hubungan dasar optimization pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimization dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (optimization) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada optimization umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimization bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimization dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada optimization diambil kasus yang memuat optimization, lalu optimization dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimization dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimization harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada optimization. Ruang subbab sebelumnya ("Pengertian optimization dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme optimization langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian optimization dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme optimization langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada optimization dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada optimization, kekeliruan khas pembaca adalah tertukar antara optimization dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme optimization langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian besaran dan hubungan kunci pada optimization. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok optimization tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme optimization langkah demi langkah dalam besaran dan hubungan kunci pada optimization</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimization sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (optimization) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada optimization umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimization diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimization pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimization dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada optimization, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimization yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimization dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada optimization. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar optimization") dan subbab berikutnya ("Pertanyaan terbuka terkait optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimization sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada optimization rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada optimization. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kepadatan mesh menentukan akurasi dan waktu komputasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian besaran dan hubungan kunci pada optimization. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai optimization — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait optimization dalam besaran dan hubungan kunci pada optimization</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimization, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (optimization) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada optimization umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimization.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimization, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada optimization yang memuat optimization: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada optimization baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimization diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimization, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada optimization. Ruang subbab sebelumnya ("Mekanisme optimization langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme optimization langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian besaran dan hubungan kunci pada optimization. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimization dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan optimization dalam besaran dan hubungan kunci pada optimization</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimization dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Unsur istilah yang menyusunnya (optimization) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada optimization umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimization bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimization dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada optimization diambil kasus yang memuat optimization, lalu optimization dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimization dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimization harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada optimization. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait optimization") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada optimization dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada optimization, kekeliruan khas pembaca adalah tertukar antara optimization dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian besaran dan hubungan kunci pada optimization. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimization dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam optimization dalam besaran dan hubungan kunci pada optimization</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimization dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — optimization — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada optimization. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimization bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimization dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada optimization diambil kasus yang memuat optimization, lalu optimization dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimization dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimization harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada optimization dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada optimization untuk dipakai pada bab berikutnya, "Mekanisme di balik optimization". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada optimization dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Mekanisme di balik optimization</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar optimization; Bukti, data, dan contoh pendukung optimization; Salah tafsir yang lazim mengenai optimization; Teknik pengukuran yang terkait dengan optimization. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik optimization sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian mekanisme di balik optimization. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimization dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik optimization</li>
    <li>Pokok hubungan dasar optimization pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimization sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — optimization — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik optimization. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimization diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimization pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimization dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada optimization, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimization yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimization dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik optimization dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, optimization meletakkan bekal bagi seluruh rangkaian mekanisme di balik optimization. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimization sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada optimization rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik optimization. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem model perangkat SPICE tersedia langsung dari pustaka, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian mekanisme di balik optimization. Pada akhir subbab, pembaca sanggup membedakan optimization dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik optimization.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik optimization</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung optimization pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimization dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (optimization) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik optimization umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimization bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimization dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik optimization diambil kasus yang memuat optimization, lalu optimization dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimization dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimization harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik optimization dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar optimization") dan subbab berikutnya ("Salah tafsir yang lazim mengenai optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mekanisme di balik optimization dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian mekanisme di balik optimization. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai optimization — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai optimization dalam mekanisme di balik optimization</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimization sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (optimization) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik optimization umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimization diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimization pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimization dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada optimization, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimization yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimization dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik optimization dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung optimization") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimization sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada optimization rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik optimization. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kopling FDTD-SPICE menangani elemen nonlinear, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian mekanisme di balik optimization. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimization dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan optimization dalam mekanisme di balik optimization</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimization dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (optimization) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik optimization umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimization bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimization dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik optimization diambil kasus yang memuat optimization, lalu optimization dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimization dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimization harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik optimization. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai optimization") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mekanisme di balik optimization dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada optimization, kekeliruan khas pembaca adalah tertukar antara optimization dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian mekanisme di balik optimization. Pada akhir subbab, pembaca sanggup membedakan optimization dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik optimization.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam optimization dalam mekanisme di balik optimization</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimization dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — optimization — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik optimization. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimization bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimization dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik optimization diambil kasus yang memuat optimization, lalu optimization dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimization dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimization harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik optimization. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan optimization") dan subbab berikutnya ("Sintesis sementara mengenai optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mekanisme di balik optimization dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian mekanisme di balik optimization. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai optimization — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai optimization dalam mekanisme di balik optimization</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimization, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — optimization — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik optimization, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimization.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimization, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik optimization yang memuat optimization: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada optimization baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimization diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimization, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik optimization. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik optimization untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada radiation pattern". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Parameter penentu dan sensitivitasnya pada radiation pattern</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian radiation pattern dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung radiation pattern; Penerapan radiation pattern pada kasus nyata; Salah tafsir yang lazim mengenai radiation pattern. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada radiation pattern sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian radiation pattern dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan radiation pattern secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada radiation pattern. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok radiation pattern tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian radiation pattern dalam parameter penentu dan sensitivitasnya pada radiation pattern</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: radiation pattern dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — radiation pattern — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada radiation pattern. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada radiation pattern bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal radiation pattern dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada radiation pattern diambil kasus yang memuat radiation pattern, lalu radiation pattern dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data radiation pattern dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga radiation pattern harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada radiation pattern. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung radiation pattern") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, radiation pattern meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada radiation pattern. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung radiation pattern", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada radiation pattern dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung radiation pattern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan radiation pattern secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada radiation pattern. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok radiation pattern tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada radiation pattern</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung radiation pattern pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: radiation pattern dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (radiation pattern) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada radiation pattern umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada radiation pattern bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal radiation pattern dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada radiation pattern diambil kasus yang memuat radiation pattern, lalu radiation pattern dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data radiation pattern dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga radiation pattern harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada radiation pattern dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian radiation pattern dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan radiation pattern pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian radiation pattern dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, radiation pattern kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan radiation pattern pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada radiation pattern dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan radiation pattern pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan radiation pattern secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada radiation pattern. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai radiation pattern — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan radiation pattern pada kasus nyata dalam parameter penentu dan sensitivitasnya pada radiation pattern</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: radiation pattern dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — radiation pattern — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada radiation pattern, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada radiation pattern bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal radiation pattern dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada radiation pattern diambil kasus yang memuat radiation pattern, lalu radiation pattern dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data radiation pattern dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga radiation pattern harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada radiation pattern. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung radiation pattern") dan subbab berikutnya ("Salah tafsir yang lazim mengenai radiation pattern") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung radiation pattern" sebagai bekal masuk; tanpa bekal itu, radiation pattern kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai radiation pattern", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada radiation pattern dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada radiation pattern, kekeliruan khas pembaca adalah tertukar antara radiation pattern dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai radiation pattern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan radiation pattern secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada radiation pattern. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil radiation pattern dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai radiation pattern dalam parameter penentu dan sensitivitasnya pada radiation pattern</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah radiation pattern, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — radiation pattern — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada radiation pattern. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks radiation pattern.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada radiation pattern, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada radiation pattern yang memuat radiation pattern: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada radiation pattern baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada radiation pattern diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada radiation pattern, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada radiation pattern. Ruang subbab sebelumnya ("Penerapan radiation pattern pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan radiation pattern") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan radiation pattern pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, radiation pattern kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan radiation pattern", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada radiation pattern ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SPICE menganalisis DC, AC, dan transien rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan radiation pattern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan radiation pattern secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada radiation pattern. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil radiation pattern dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan radiation pattern dalam parameter penentu dan sensitivitasnya pada radiation pattern</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: radiation pattern dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (radiation pattern) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada radiation pattern umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada radiation pattern bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal radiation pattern dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada radiation pattern diambil kasus yang memuat radiation pattern, lalu radiation pattern dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data radiation pattern dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga radiation pattern harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada radiation pattern. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai radiation pattern") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam radiation pattern") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai radiation pattern" sebagai bekal masuk; tanpa bekal itu, radiation pattern kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam radiation pattern", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada radiation pattern dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada radiation pattern, kekeliruan khas pembaca adalah tertukar antara radiation pattern dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam radiation pattern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan radiation pattern secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada radiation pattern. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil radiation pattern dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam radiation pattern dalam parameter penentu dan sensitivitasnya pada radiation pattern</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti radiation pattern sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (radiation pattern) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada radiation pattern umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur radiation pattern diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi radiation pattern pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus radiation pattern dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada radiation pattern, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data radiation pattern yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang radiation pattern dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada radiation pattern. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan radiation pattern") dan subbab berikutnya ("Sintesis sementara mengenai radiation pattern") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan radiation pattern" sebagai bekal masuk; tanpa bekal itu, radiation pattern kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai radiation pattern", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil radiation pattern sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai radiation pattern</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan radiation pattern secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada radiation pattern. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok radiation pattern tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai radiation pattern dalam parameter penentu dan sensitivitasnya pada radiation pattern</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti radiation pattern sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — radiation pattern — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada radiation pattern, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur radiation pattern diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi radiation pattern pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus radiation pattern dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada radiation pattern, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data radiation pattern yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang radiation pattern dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada radiation pattern. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam radiation pattern") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam radiation pattern" sebagai bekal masuk; tanpa bekal itu, radiation pattern kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada radiation pattern untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi di desain antena". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil radiation pattern sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Model teoretis untuk aplikasi di desain antena</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui mekanisme aplikasi di desain antena langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi di desain antena; Salah tafsir yang lazim mengenai aplikasi di desain antena; Pertanyaan terbuka terkait aplikasi di desain antena. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi di desain antena sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi di desain antena langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian model teoretis untuk aplikasi di desain antena. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di desain antena tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di desain antena langkah demi langkah dalam model teoretis untuk aplikasi di desain antena</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain antena sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (aplikasi di desain antena) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di desain antena umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain antena diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain antena pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain antena dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada aplikasi di desain antena, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain antena yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain antena dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di desain antena. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di desain antena meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi di desain antena. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di desain antena", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain antena sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di desain antena rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi di desain antena. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi di desain antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian model teoretis untuk aplikasi di desain antena. Pada akhir subbab, pembaca sanggup membedakan aplikasi di desain antena dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di desain antena.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk aplikasi di desain antena</li>
    <li>Pokok kegagalan model aplikasi di desain antena pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain antena dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — aplikasi di desain antena — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di desain antena. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain antena bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain antena dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di desain antena diambil kasus yang memuat aplikasi di desain antena, lalu aplikasi di desain antena dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain antena dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain antena harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di desain antena. Ruang subbab sebelumnya ("Mekanisme aplikasi di desain antena langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di desain antena langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di desain antena", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di desain antena dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di desain antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian model teoretis untuk aplikasi di desain antena. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di desain antena tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di desain antena dalam model teoretis untuk aplikasi di desain antena</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain antena dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di desain antena — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di desain antena, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain antena bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain antena dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di desain antena diambil kasus yang memuat aplikasi di desain antena, lalu aplikasi di desain antena dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain antena dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain antena harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di desain antena. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di desain antena") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di desain antena" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di desain antena", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di desain antena dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di desain antena, kekeliruan khas pembaca adalah tertukar antara aplikasi di desain antena dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di desain antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian model teoretis untuk aplikasi di desain antena. Pada akhir subbab, pembaca sanggup membedakan aplikasi di desain antena dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di desain antena.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di desain antena dalam model teoretis untuk aplikasi di desain antena</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di desain antena, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (aplikasi di desain antena) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di desain antena umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di desain antena.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di desain antena, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di desain antena yang memuat aplikasi di desain antena: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada aplikasi di desain antena baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di desain antena diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di desain antena, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di desain antena dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di desain antena") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di desain antena" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di desain antena", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di desain antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian model teoretis untuk aplikasi di desain antena. Pada akhir subbab, pembaca sanggup membedakan aplikasi di desain antena dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di desain antena.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di desain antena dalam model teoretis untuk aplikasi di desain antena</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain antena sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di desain antena — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di desain antena, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain antena diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain antena pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain antena dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada aplikasi di desain antena, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain antena yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain antena dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di desain antena dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di desain antena") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di desain antena" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di desain antena", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain antena sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di desain antena rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi di desain antena. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem metode elemen hingga bekerja di kawasan frekuensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di desain antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian model teoretis untuk aplikasi di desain antena. Pada akhir subbab, pembaca sanggup membedakan aplikasi di desain antena dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di desain antena.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di desain antena dalam model teoretis untuk aplikasi di desain antena</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di desain antena, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (aplikasi di desain antena) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di desain antena umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di desain antena.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di desain antena, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di desain antena yang memuat aplikasi di desain antena: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada aplikasi di desain antena baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di desain antena diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di desain antena, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di desain antena. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di desain antena" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi di desain antena untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi di desain antena". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Batas keabsahan uraian tentang aplikasi di desain antena</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian aplikasi di desain antena dan kedudukannya dalam bab ini; Mekanisme aplikasi di desain antena langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di desain antena; Penerapan aplikasi di desain antena pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi di desain antena sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di desain antena dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di desain antena. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di desain antena — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di desain antena dalam batas keabsahan uraian tentang aplikasi di desain antena</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di desain antena, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (aplikasi di desain antena) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di desain antena umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di desain antena.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di desain antena, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di desain antena yang memuat aplikasi di desain antena: diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada aplikasi di desain antena baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di desain antena diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di desain antena, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di desain antena. Ruang subbab berikutnya ("Mekanisme aplikasi di desain antena langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di desain antena meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi di desain antena. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di desain antena langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di desain antena langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di desain antena. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di desain antena — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di desain antena langkah demi langkah dalam batas keabsahan uraian tentang aplikasi di desain antena</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain antena dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — aplikasi di desain antena — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di desain antena. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain antena bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain antena dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di desain antena diambil kasus yang memuat aplikasi di desain antena, lalu aplikasi di desain antena dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain antena dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain antena harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di desain antena. Ruang subbab sebelumnya ("Pengertian aplikasi di desain antena dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di desain antena dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di desain antena", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di desain antena dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di desain antena, kekeliruan khas pembaca adalah tertukar antara aplikasi di desain antena dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di desain antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di desain antena. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di desain antena dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi di desain antena</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di desain antena pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain antena dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (aplikasi di desain antena) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di desain antena umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain antena bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain antena dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di desain antena diambil kasus yang memuat aplikasi di desain antena, lalu aplikasi di desain antena dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain antena dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain antena harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di desain antena. Ruang subbab sebelumnya ("Mekanisme aplikasi di desain antena langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi di desain antena pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di desain antena langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di desain antena pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di desain antena dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi di desain antena pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di desain antena. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di desain antena tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di desain antena pada kasus nyata dalam batas keabsahan uraian tentang aplikasi di desain antena</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain antena sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — aplikasi di desain antena — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di desain antena. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain antena diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain antena pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain antena dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada aplikasi di desain antena, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain antena yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain antena dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di desain antena dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di desain antena") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di desain antena" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di desain antena", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain antena sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di desain antena rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi di desain antena. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kepadatan mesh menentukan akurasi dan waktu komputasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi di desain antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di desain antena. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di desain antena — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di desain antena dalam batas keabsahan uraian tentang aplikasi di desain antena</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain antena sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — aplikasi di desain antena — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di desain antena. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain antena diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain antena pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain antena dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada aplikasi di desain antena, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain antena yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain antena dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di desain antena. Ruang subbab sebelumnya ("Penerapan aplikasi di desain antena pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di desain antena pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di desain antena", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain antena sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di desain antena rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi di desain antena. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kopling FDTD-SPICE menangani elemen nonlinear, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di desain antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di desain antena. Pada akhir subbab, pembaca sanggup membedakan aplikasi di desain antena dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi di desain antena.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di desain antena dalam batas keabsahan uraian tentang aplikasi di desain antena</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain antena dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di desain antena — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di desain antena, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain antena bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain antena dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di desain antena diambil kasus yang memuat aplikasi di desain antena, lalu aplikasi di desain antena dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain antena dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain antena harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di desain antena. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di desain antena" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi di desain antena untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang HFSS (Ansys)". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di desain antena dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Sejarah perkembangan pemahaman tentang HFSS (Ansys)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui mekanisme HFSS (Ansys) langkah demi langkah; Bukti, data, dan contoh pendukung HFSS (Ansys); Penerapan HFSS (Ansys) pada kasus nyata; Batas keabsahan dan kegagalan model HFSS (Ansys). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang HFSS (Ansys) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme HFSS (Ansys) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang HFSS (Ansys). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil HFSS (Ansys) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme HFSS (Ansys) langkah demi langkah dalam sejarah perkembangan pemahaman tentang HFSS (Ansys)</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah HFSS (Ansys), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — HFSS (Ansys) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang HFSS (Ansys), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks HFSS (Ansys).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada HFSS (Ansys), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang HFSS (Ansys) yang memuat HFSS (Ansys): diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada HFSS (Ansys) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada HFSS (Ansys) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada HFSS (Ansys), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang HFSS (Ansys). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, HFSS (Ansys) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang HFSS (Ansys). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada HFSS (Ansys) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (metode elemen hingga bekerja di kawasan frekuensi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang HFSS (Ansys). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil HFSS (Ansys) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang HFSS (Ansys)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung HFSS (Ansys) pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah HFSS (Ansys), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — HFSS (Ansys) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang HFSS (Ansys), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks HFSS (Ansys).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada HFSS (Ansys), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang HFSS (Ansys) yang memuat HFSS (Ansys): diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada HFSS (Ansys) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada HFSS (Ansys) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada HFSS (Ansys), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang HFSS (Ansys) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme HFSS (Ansys) langkah demi langkah") dan subbab berikutnya ("Penerapan HFSS (Ansys) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme HFSS (Ansys) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan HFSS (Ansys) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan HFSS (Ansys) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang HFSS (Ansys). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai HFSS (Ansys) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan HFSS (Ansys) pada kasus nyata dalam sejarah perkembangan pemahaman tentang HFSS (Ansys)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti HFSS (Ansys) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — HFSS (Ansys) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang HFSS (Ansys), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur HFSS (Ansys) diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi HFSS (Ansys) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus HFSS (Ansys) dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada HFSS (Ansys), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data HFSS (Ansys) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang HFSS (Ansys) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang HFSS (Ansys) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung HFSS (Ansys)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil HFSS (Ansys) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada HFSS (Ansys) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang HFSS (Ansys). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kopling FDTD-SPICE menangani elemen nonlinear, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang HFSS (Ansys). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil HFSS (Ansys) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang HFSS (Ansys)</li>
    <li>Pokok kegagalan model HFSS (Ansys) pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: HFSS (Ansys) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada HFSS (Ansys) bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal HFSS (Ansys) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang HFSS (Ansys) diambil kasus yang memuat HFSS (Ansys), lalu HFSS (Ansys) dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data HFSS (Ansys) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga HFSS (Ansys) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang HFSS (Ansys). Ruang subbab sebelumnya ("Penerapan HFSS (Ansys) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan HFSS (Ansys) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang HFSS (Ansys) dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang HFSS (Ansys). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok HFSS (Ansys) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait HFSS (Ansys) dalam sejarah perkembangan pemahaman tentang HFSS (Ansys)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: HFSS (Ansys) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (HFSS (Ansys)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang HFSS (Ansys) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada HFSS (Ansys) bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal HFSS (Ansys) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang HFSS (Ansys) diambil kasus yang memuat HFSS (Ansys), lalu HFSS (Ansys) dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data HFSS (Ansys) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga HFSS (Ansys) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang HFSS (Ansys). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang HFSS (Ansys) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan optimization". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang HFSS (Ansys) dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Contoh penerapan gagasan optimization</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui mekanisme optimization langkah demi langkah; Penerapan optimization pada kasus nyata; Batas keabsahan dan kegagalan model optimization; Pertanyaan terbuka terkait optimization. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan optimization sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme optimization langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian contoh penerapan gagasan optimization. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok optimization tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme optimization langkah demi langkah dalam contoh penerapan gagasan optimization</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimization sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — optimization — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan optimization. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimization diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimization pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimization dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada optimization, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimization yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimization dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan optimization. Ruang subbab berikutnya ("Penerapan optimization pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, optimization meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan optimization. Ke depan, hasilnya diteruskan ke "Penerapan optimization pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimization sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada optimization rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan optimization. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kepadatan mesh menentukan akurasi dan waktu komputasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan optimization pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian contoh penerapan gagasan optimization. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil optimization dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan optimization pada kasus nyata dalam contoh penerapan gagasan optimization</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimization dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (optimization) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan optimization umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimization bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimization dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan optimization diambil kasus yang memuat optimization, lalu optimization dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimization dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimization harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan optimization dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme optimization langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme optimization langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan optimization dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada optimization, kekeliruan khas pembaca adalah tertukar antara optimization dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian contoh penerapan gagasan optimization. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai optimization — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan optimization</li>
    <li>Pokok kegagalan model optimization pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: optimization dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Pembaca dikenalkan pada kosakata pokoknya — optimization — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan optimization, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada optimization bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal optimization dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan optimization diambil kasus yang memuat optimization, lalu optimization dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data optimization dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga optimization harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan optimization. Ruang subbab sebelumnya ("Penerapan optimization pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan optimization pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan optimization dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian contoh penerapan gagasan optimization. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok optimization tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait optimization dalam contoh penerapan gagasan optimization</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti optimization sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — optimization — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan optimization, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur optimization diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi optimization pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus optimization dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada optimization, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data optimization yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang optimization dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan optimization. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model optimization") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan optimization", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil optimization sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan optimization</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan optimization secara tepat dalam rangkaian contoh penerapan gagasan optimization. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok optimization tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan optimization dalam contoh penerapan gagasan optimization</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah optimization, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — optimization — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan optimization, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks optimization.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada optimization, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan optimization yang memuat optimization: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada optimization baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada optimization diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada optimization, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan optimization. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait optimization") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait optimization" sebagai bekal masuk; tanpa bekal itu, optimization kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan optimization untuk dipakai pada bab berikutnya, "Teknik analisis terkait s-parameter simulation". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada optimization ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SPICE menganalisis DC, AC, dan transien rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Teknik analisis terkait s-parameter simulation</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian s-parameter simulation dan kedudukannya dalam bab ini; Mekanisme s-parameter simulation langkah demi langkah; Penerapan s-parameter simulation pada kasus nyata; Salah tafsir yang lazim mengenai s-parameter simulation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait s-parameter simulation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian s-parameter simulation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan s-parameter simulation secara tepat dalam rangkaian teknik analisis terkait s-parameter simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai s-parameter simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian s-parameter simulation dalam teknik analisis terkait s-parameter simulation</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah s-parameter simulation, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — s-parameter simulation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait s-parameter simulation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks s-parameter simulation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada s-parameter simulation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait s-parameter simulation yang memuat s-parameter simulation: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada s-parameter simulation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada s-parameter simulation diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada s-parameter simulation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait s-parameter simulation. Ruang subbab berikutnya ("Mekanisme s-parameter simulation langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, s-parameter simulation meletakkan bekal bagi seluruh rangkaian teknik analisis terkait s-parameter simulation. Ke depan, hasilnya diteruskan ke "Mekanisme s-parameter simulation langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme s-parameter simulation langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan s-parameter simulation secara tepat dalam rangkaian teknik analisis terkait s-parameter simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil s-parameter simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme s-parameter simulation langkah demi langkah dalam teknik analisis terkait s-parameter simulation</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti s-parameter simulation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (s-parameter simulation) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait s-parameter simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur s-parameter simulation diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi s-parameter simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus s-parameter simulation dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada s-parameter simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data s-parameter simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang s-parameter simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait s-parameter simulation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian s-parameter simulation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan s-parameter simulation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian s-parameter simulation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, s-parameter simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan s-parameter simulation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil s-parameter simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada s-parameter simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait s-parameter simulation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SPICE menganalisis DC, AC, dan transien rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan s-parameter simulation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan s-parameter simulation secara tepat dalam rangkaian teknik analisis terkait s-parameter simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai s-parameter simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan s-parameter simulation pada kasus nyata dalam teknik analisis terkait s-parameter simulation</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti s-parameter simulation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (s-parameter simulation) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait s-parameter simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur s-parameter simulation diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi s-parameter simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus s-parameter simulation dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada s-parameter simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data s-parameter simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang s-parameter simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait s-parameter simulation. Ruang subbab sebelumnya ("Mekanisme s-parameter simulation langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai s-parameter simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme s-parameter simulation langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, s-parameter simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai s-parameter simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil s-parameter simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada s-parameter simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait s-parameter simulation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai s-parameter simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan s-parameter simulation secara tepat dalam rangkaian teknik analisis terkait s-parameter simulation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil s-parameter simulation dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai s-parameter simulation dalam teknik analisis terkait s-parameter simulation</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti s-parameter simulation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — s-parameter simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait s-parameter simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur s-parameter simulation diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi s-parameter simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus s-parameter simulation dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada s-parameter simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data s-parameter simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang s-parameter simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait s-parameter simulation. Ruang subbab sebelumnya ("Penerapan s-parameter simulation pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan s-parameter simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan s-parameter simulation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, s-parameter simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan s-parameter simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil s-parameter simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada s-parameter simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait s-parameter simulation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SPICE menganalisis DC, AC, dan transien rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan s-parameter simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan s-parameter simulation secara tepat dalam rangkaian teknik analisis terkait s-parameter simulation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok s-parameter simulation tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan s-parameter simulation dalam teknik analisis terkait s-parameter simulation</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti s-parameter simulation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (s-parameter simulation) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait s-parameter simulation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur s-parameter simulation diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi s-parameter simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus s-parameter simulation dari awal sampai akhir: rumusan soal, penerapan pakem model perangkat SPICE tersedia langsung dari pustaka pada s-parameter simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data s-parameter simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang s-parameter simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait s-parameter simulation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai s-parameter simulation") dan subbab berikutnya ("Sintesis sementara mengenai s-parameter simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai s-parameter simulation" sebagai bekal masuk; tanpa bekal itu, s-parameter simulation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai s-parameter simulation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil s-parameter simulation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada s-parameter simulation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait s-parameter simulation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai s-parameter simulation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan s-parameter simulation secara tepat dalam rangkaian teknik analisis terkait s-parameter simulation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai s-parameter simulation — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai s-parameter simulation dalam teknik analisis terkait s-parameter simulation</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti s-parameter simulation sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — s-parameter simulation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait s-parameter simulation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur s-parameter simulation diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi s-parameter simulation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus s-parameter simulation dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada s-parameter simulation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data s-parameter simulation yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang s-parameter simulation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait s-parameter simulation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan s-parameter simulation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan s-parameter simulation" sebagai bekal masuk; tanpa bekal itu, s-parameter simulation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait s-parameter simulation untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang aplikasi di desain antena". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil s-parameter simulation sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Sejarah perkembangan pemahaman tentang aplikasi di desain antena</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui mekanisme aplikasi di desain antena langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di desain antena; Penerapan aplikasi di desain antena pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di desain antena. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang aplikasi di desain antena sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi di desain antena langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di desain antena. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di desain antena — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di desain antena langkah demi langkah dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain antena sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — aplikasi di desain antena — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain antena diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain antena pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain antena dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada aplikasi di desain antena, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain antena yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain antena dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di desain antena meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang aplikasi di desain antena. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di desain antena", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain antena sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di desain antena rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem model perangkat SPICE tersedia langsung dari pustaka, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di desain antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di desain antena. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di desain antena dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di desain antena pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di desain antena, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di desain antena — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi di desain antena, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di desain antena.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di desain antena, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang aplikasi di desain antena yang memuat aplikasi di desain antena: diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada aplikasi di desain antena baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di desain antena diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di desain antena, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena. Ruang subbab sebelumnya ("Mekanisme aplikasi di desain antena langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi di desain antena pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di desain antena langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di desain antena pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di desain antena pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di desain antena. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di desain antena — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di desain antena pada kasus nyata dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain antena dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — aplikasi di desain antena — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain antena bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain antena dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di desain antena diambil kasus yang memuat aplikasi di desain antena, lalu aplikasi di desain antena dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain antena dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain antena harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di desain antena") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di desain antena" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di desain antena", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di desain antena dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di desain antena, kekeliruan khas pembaca adalah tertukar antara aplikasi di desain antena dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi di desain antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di desain antena. Pada akhir subbab, pembaca sanggup membedakan aplikasi di desain antena dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena</li>
    <li>Pokok kegagalan model aplikasi di desain antena pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain antena sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di desain antena — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi di desain antena, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain antena diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain antena pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain antena dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada aplikasi di desain antena, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain antena yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain antena dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena. Ruang subbab sebelumnya ("Penerapan aplikasi di desain antena pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di desain antena pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di desain antena", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain antena sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di desain antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di desain antena. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di desain antena tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di desain antena dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di desain antena sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (aplikasi di desain antena) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi di desain antena umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di desain antena diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di desain antena pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di desain antena dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada aplikasi di desain antena, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di desain antena yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di desain antena dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di desain antena") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di desain antena" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di desain antena", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di desain antena sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di desain antena</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di desain antena secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di desain antena. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di desain antena dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di desain antena dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di desain antena dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — aplikasi di desain antena — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di desain antena bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di desain antena dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di desain antena diambil kasus yang memuat aplikasi di desain antena, lalu aplikasi di desain antena dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di desain antena dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di desain antena harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi di desain antena. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di desain antena") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di desain antena" sebagai bekal masuk; tanpa bekal itu, aplikasi di desain antena kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang aplikasi di desain antena untuk dipakai pada bab berikutnya, "Mekanisme di balik HFSS (Ansys)". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di desain antena dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Mekanisme di balik HFSS (Ansys)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar HFSS (Ansys); Bukti, data, dan contoh pendukung HFSS (Ansys); Penerapan HFSS (Ansys) pada kasus nyata; Batas keabsahan dan kegagalan model HFSS (Ansys). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik HFSS (Ansys) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian mekanisme di balik HFSS (Ansys). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil HFSS (Ansys) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik HFSS (Ansys)</li>
    <li>Pokok hubungan dasar HFSS (Ansys) pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah HFSS (Ansys), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks HFSS (Ansys).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada HFSS (Ansys), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik HFSS (Ansys) yang memuat HFSS (Ansys): diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada HFSS (Ansys) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada HFSS (Ansys) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada HFSS (Ansys), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik HFSS (Ansys) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, HFSS (Ansys) meletakkan bekal bagi seluruh rangkaian mekanisme di balik HFSS (Ansys). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada HFSS (Ansys) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (metode elemen hingga bekerja di kawasan frekuensi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian mekanisme di balik HFSS (Ansys). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai HFSS (Ansys) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik HFSS (Ansys)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung HFSS (Ansys) pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: HFSS (Ansys) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada HFSS (Ansys) bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal HFSS (Ansys) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik HFSS (Ansys) diambil kasus yang memuat HFSS (Ansys), lalu HFSS (Ansys) dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data HFSS (Ansys) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga HFSS (Ansys) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik HFSS (Ansys). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar HFSS (Ansys)") dan subbab berikutnya ("Penerapan HFSS (Ansys) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan HFSS (Ansys) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mekanisme di balik HFSS (Ansys) dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan HFSS (Ansys) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian mekanisme di balik HFSS (Ansys). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai HFSS (Ansys) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan HFSS (Ansys) pada kasus nyata dalam mekanisme di balik HFSS (Ansys)</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti HFSS (Ansys) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur HFSS (Ansys) diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi HFSS (Ansys) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus HFSS (Ansys) dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada HFSS (Ansys), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data HFSS (Ansys) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang HFSS (Ansys) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik HFSS (Ansys) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung HFSS (Ansys)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil HFSS (Ansys) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada HFSS (Ansys) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik HFSS (Ansys). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem metode elemen hingga bekerja di kawasan frekuensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian mekanisme di balik HFSS (Ansys). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok HFSS (Ansys) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik HFSS (Ansys)</li>
    <li>Pokok kegagalan model HFSS (Ansys) pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: HFSS (Ansys) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — HFSS (Ansys) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik HFSS (Ansys). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada HFSS (Ansys) bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal HFSS (Ansys) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik HFSS (Ansys) diambil kasus yang memuat HFSS (Ansys), lalu HFSS (Ansys) dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data HFSS (Ansys) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga HFSS (Ansys) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik HFSS (Ansys). Ruang subbab sebelumnya ("Penerapan HFSS (Ansys) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan HFSS (Ansys) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan HFSS (Ansys)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mekanisme di balik HFSS (Ansys) dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan HFSS (Ansys)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan HFSS (Ansys) secara tepat dalam rangkaian mekanisme di balik HFSS (Ansys). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil HFSS (Ansys) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan HFSS (Ansys) dalam mekanisme di balik HFSS (Ansys)</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: HFSS (Ansys) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Pembaca dikenalkan pada kosakata pokoknya — HFSS (Ansys) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik HFSS (Ansys), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada HFSS (Ansys) bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal HFSS (Ansys) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik HFSS (Ansys) diambil kasus yang memuat HFSS (Ansys), lalu HFSS (Ansys) dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data HFSS (Ansys) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga HFSS (Ansys) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik HFSS (Ansys). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model HFSS (Ansys)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model HFSS (Ansys)" sebagai bekal masuk; tanpa bekal itu, HFSS (Ansys) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik HFSS (Ansys) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan mekanisme di balik HFSS (Ansys) dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada HFSS (Ansys), kekeliruan khas pembaca adalah tertukar antara HFSS (Ansys) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Simulasi Antena: HFSS dan CST" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kepadatan mesh menentukan akurasi dan waktu komputasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (model perangkat SPICE tersedia langsung dari pustaka); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kepadatan mesh menentukan akurasi dan waktu komputasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: simulasi Antena: HFSS dan CST. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (FDTD memperbarui medan pada grid Yee langkah demi langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>
