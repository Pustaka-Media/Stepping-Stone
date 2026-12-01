<h1>Motor Stepper: Bipolar vs Unipolar</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Stepper motor (1.8°/step, 200 steps/rev); bipolar (H-bridge) vs unipolar (center-tap); driver A4988; microstepping; torque curve; aplikasi CNC dan 3D printer. TIDAK membahas servo (dibahas di Buku 17, rumpun Motor Kecil, Stepper, dan Mesin Listrik Khusus)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar dengan pakem microstepping menghaluskan langkah sampai ±0,1 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar dengan pakem servo berumpan balik encoder dengan kendali PID; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (torsi tahan stepper unggul di bawah 300 rpm); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan balik encoder dengan kendali PID pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar untuk dipakai pada bab berikutnya, "Pendalaman: stepper motor (1.8°/step, 200 steps/rev)". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (stepper standar 1,8 derajat per langkah; 0,9 setengah langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pendalaman: stepper motor (1.8°/step, 200 steps/rev)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian stepper motor (1.8°/step, 200 steps/rev) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev); Penerapan stepper motor (1.8°/step, 200 steps/rev) pada kasus nyata; Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: stepper motor (1.8°/step, 200 steps/rev) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian stepper motor (1.8°/step, 200 steps/rev) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian pendalaman: stepper motor (1.8°/step, 200 steps/rev). Pada akhir subbab, pembaca sanggup membedakan stepper motor (1.8°/step dari 200 steps/rev) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian stepper motor (1.8°/step dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti stepper motor (1.8°/step, 200 steps/rev) sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Unsur istilah yang menyusunnya (stepper motor (1.8°/step; 200 steps/rev)) diurai lebih dulu, sebab kekeliruan pada pendalaman: stepper motor (1.8°/step, 200 steps/rev) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur stepper motor (1.8°/step, 200 steps/rev) diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi stepper motor (1.8°/step, 200 steps/rev) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus stepper motor (1.8°/step dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada stepper motor (1.8°/step, 200 steps/rev), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data stepper motor (1.8°/step yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang stepper motor (1.8°/step, 200 steps/rev) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: stepper motor (1.8°/step, 200 steps/rev) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, stepper motor (1.8°/step, 200 steps/rev) meletakkan bekal bagi seluruh rangkaian pendalaman: stepper motor (1.8°/step, 200 steps/rev). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil stepper motor (1.8°/step, 200 steps/rev) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian pendalaman: stepper motor (1.8°/step, 200 steps/rev). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stepper motor (1.8°/step tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok hubungan dasar stepper motor (1.8°/step pada subbab ini</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: stepper motor (1.8°/step, 200 steps/rev) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Istilah penyusunnya — stepper motor (1.8°/step; 200 steps/rev) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada stepper motor (1.8°/step, 200 steps/rev) bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal stepper motor (1.8°/step, 200 steps/rev) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: stepper motor (1.8°/step, 200 steps/rev) diambil kasus yang memuat stepper motor (1.8°/step, lalu stepper motor (1.8°/step, 200 steps/rev) dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data stepper motor (1.8°/step dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga stepper motor (1.8°/step, 200 steps/rev) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Pengertian stepper motor (1.8°/step, 200 steps/rev) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan stepper motor (1.8°/step, 200 steps/rev) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian stepper motor (1.8°/step, 200 steps/rev) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan stepper motor (1.8°/step, 200 steps/rev) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan pendalaman: stepper motor (1.8°/step, 200 steps/rev) dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada stepper motor (1.8°/step, 200 steps/rev), kekeliruan khas pembaca adalah tertukar antara stepper motor (1.8°/step dan 200 steps/rev), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan stepper motor (1.8°/step, 200 steps/rev) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian pendalaman: stepper motor (1.8°/step, 200 steps/rev). Pada akhir subbab, pembaca sanggup membedakan stepper motor (1.8°/step dari 200 steps/rev) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan stepper motor (1.8°/step dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stepper motor (1.8°/step, 200 steps/rev), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — stepper motor (1.8°/step; 200 steps/rev) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: stepper motor (1.8°/step, 200 steps/rev), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stepper motor (1.8°/step, 200 steps/rev).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: stepper motor (1.8°/step, 200 steps/rev) yang memuat stepper motor (1.8°/step: diketahui dan ditanyakan ditulis lebih dulu, pakem microstepping menghaluskan langkah sampai ±0,1 derajat diterapkan pada stepper motor (1.8°/step, 200 steps/rev) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stepper motor (1.8°/step diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem servo berumpan balik encoder dengan kendali PID dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada stepper motor (1.8°/step, 200 steps/rev) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (torsi tahan stepper unggul di bawah 300 rpm); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian pendalaman: stepper motor (1.8°/step, 200 steps/rev). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai stepper motor (1.8°/step — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai stepper motor (1.8°/step dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stepper motor (1.8°/step, 200 steps/rev), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Unsur istilah yang menyusunnya (stepper motor (1.8°/step; 200 steps/rev)) diurai lebih dulu, sebab kekeliruan pada pendalaman: stepper motor (1.8°/step, 200 steps/rev) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stepper motor (1.8°/step, 200 steps/rev).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: stepper motor (1.8°/step, 200 steps/rev) yang memuat stepper motor (1.8°/step: diketahui dan ditanyakan ditulis lebih dulu, pakem microstepping menghaluskan langkah sampai ±0,1 derajat diterapkan pada stepper motor (1.8°/step, 200 steps/rev) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stepper motor (1.8°/step diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: stepper motor (1.8°/step, 200 steps/rev) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan stepper motor (1.8°/step, 200 steps/rev) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan stepper motor (1.8°/step, 200 steps/rev) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem servo berumpan balik encoder dengan kendali PID dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada stepper motor (1.8°/step, 200 steps/rev) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (torsi tahan stepper unggul di bawah 300 rpm); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian pendalaman: stepper motor (1.8°/step, 200 steps/rev). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai stepper motor (1.8°/step — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait stepper motor (1.8°/step dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: stepper motor (1.8°/step, 200 steps/rev) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Istilah penyusunnya — stepper motor (1.8°/step; 200 steps/rev) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada stepper motor (1.8°/step, 200 steps/rev) bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal stepper motor (1.8°/step, 200 steps/rev) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: stepper motor (1.8°/step, 200 steps/rev) diambil kasus yang memuat stepper motor (1.8°/step, lalu stepper motor (1.8°/step, 200 steps/rev) dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data stepper motor (1.8°/step dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga stepper motor (1.8°/step, 200 steps/rev) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan pendalaman: stepper motor (1.8°/step, 200 steps/rev) dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian pendalaman: stepper motor (1.8°/step, 200 steps/rev). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stepper motor (1.8°/step tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang stepper motor (1.8°/step dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stepper motor (1.8°/step, 200 steps/rev), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — stepper motor (1.8°/step; 200 steps/rev) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stepper motor (1.8°/step, 200 steps/rev).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: stepper motor (1.8°/step, 200 steps/rev) yang memuat stepper motor (1.8°/step: diketahui dan ditanyakan ditulis lebih dulu, pakem sensor Hall atau back-EMF membaca posisi rotor BLDC diterapkan pada stepper motor (1.8°/step, 200 steps/rev) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stepper motor (1.8°/step diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem microstepping menghaluskan langkah sampai ±0,1 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian pendalaman: stepper motor (1.8°/step, 200 steps/rev). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil stepper motor (1.8°/step dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai stepper motor (1.8°/step dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stepper motor (1.8°/step, 200 steps/rev), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Istilah penyusunnya — stepper motor (1.8°/step; 200 steps/rev) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stepper motor (1.8°/step, 200 steps/rev).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: stepper motor (1.8°/step, 200 steps/rev) yang memuat stepper motor (1.8°/step: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada stepper motor (1.8°/step, 200 steps/rev) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stepper motor (1.8°/step diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: stepper motor (1.8°/step, 200 steps/rev) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: stepper motor (1.8°/step, 200 steps/rev) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang microstepping". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Salah tafsir yang lazim tentang microstepping</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar microstepping; Mekanisme microstepping langkah demi langkah; Penerapan microstepping pada kasus nyata; Salah tafsir yang lazim mengenai microstepping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang microstepping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian salah tafsir yang lazim tentang microstepping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok microstepping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Pokok hubungan dasar microstepping pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah microstepping, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (microstepping) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang microstepping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks microstepping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada microstepping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang microstepping yang memuat microstepping: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada microstepping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada microstepping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada microstepping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme microstepping langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, microstepping meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang microstepping. Ke depan, hasilnya diteruskan ke "Mekanisme microstepping langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada microstepping ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (servo berumpan balik encoder dengan kendali PID); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme microstepping langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian salah tafsir yang lazim tentang microstepping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil microstepping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme microstepping langkah demi langkah dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: microstepping dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (microstepping) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang microstepping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada microstepping bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal microstepping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang microstepping diambil kasus yang memuat microstepping, lalu microstepping dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data microstepping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga microstepping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar microstepping") dan subbab berikutnya ("Penerapan microstepping pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan microstepping pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang microstepping dengan pakem servo berumpan balik encoder dengan kendali PID; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada microstepping, kekeliruan khas pembaca adalah tertukar antara microstepping dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan microstepping pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian salah tafsir yang lazim tentang microstepping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok microstepping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan microstepping pada kasus nyata dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti microstepping sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Pembaca dikenalkan pada kosakata pokoknya — microstepping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang microstepping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur microstepping diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi microstepping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus microstepping dari awal sampai akhir: rumusan soal, penerapan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik pada microstepping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data microstepping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang microstepping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang microstepping. Ruang subbab sebelumnya ("Mekanisme microstepping langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme microstepping langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil microstepping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada microstepping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang microstepping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian salah tafsir yang lazim tentang microstepping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil microstepping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai microstepping dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti microstepping sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (microstepping) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang microstepping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur microstepping diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi microstepping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus microstepping dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan balik encoder dengan kendali PID pada microstepping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data microstepping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang microstepping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan microstepping pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan microstepping pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil microstepping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada microstepping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang microstepping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian salah tafsir yang lazim tentang microstepping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok microstepping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait microstepping dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: microstepping dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — microstepping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang microstepping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada microstepping bertumpu pada pakem kelompok ini: servo berumpan balik encoder dengan kendali PID. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal microstepping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang microstepping diambil kasus yang memuat microstepping, lalu microstepping dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data microstepping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga microstepping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang microstepping. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai microstepping") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang microstepping dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian salah tafsir yang lazim tentang microstepping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai microstepping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan microstepping dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: microstepping dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (microstepping) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang microstepping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada microstepping bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal microstepping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang microstepping diambil kasus yang memuat microstepping, lalu microstepping dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data microstepping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga microstepping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang microstepping. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait microstepping") dan subbab berikutnya ("Sintesis sementara mengenai microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang microstepping dengan pakem servo berumpan balik encoder dengan kendali PID; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada microstepping, kekeliruan khas pembaca adalah tertukar antara microstepping dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian salah tafsir yang lazim tentang microstepping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil microstepping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai microstepping dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah microstepping, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Pembaca dikenalkan pada kosakata pokoknya — microstepping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang microstepping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks microstepping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada microstepping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang microstepping yang memuat microstepping: diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada microstepping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada microstepping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada microstepping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang microstepping untuk dipakai pada bab berikutnya, "Mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap); Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah; Bukti, data, dan contoh pendukung bipolar (H-bridge) vs unipolar (center-tap). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bipolar (H-bridge) vs unipolar (center-tap) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bipolar (H-bridge) vs unipolar (center-tap) dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bipolar (H-bridge) vs unipolar (center-tap) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — bipolar (H-bridge) vs unipolar (center-tap) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bipolar (H-bridge) vs unipolar (center-tap) bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bipolar (H-bridge) vs unipolar (center-tap) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap) diambil kasus yang memuat bipolar (H-bridge) vs unipolar (center-tap), lalu bipolar (H-bridge) vs unipolar (center-tap) dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bipolar (H-bridge) vs unipolar (center-tap) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bipolar (H-bridge) vs unipolar (center-tap) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bipolar (H-bridge) vs unipolar (center-tap) meletakkan bekal bagi seluruh rangkaian mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap) dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bipolar (H-bridge) vs unipolar (center-tap) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Pokok hubungan dasar bipolar (H-bridge) vs unipolar (center-tap) pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bipolar (H-bridge) vs unipolar (center-tap) sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — bipolar (H-bridge) vs unipolar (center-tap) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bipolar (H-bridge) vs unipolar (center-tap) diringkas oleh pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bipolar (H-bridge) vs unipolar (center-tap) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bipolar (H-bridge) vs unipolar (center-tap) dari awal sampai akhir: rumusan soal, penerapan pakem torsi tahan stepper unggul di bawah 300 rpm pada bipolar (H-bridge) vs unipolar (center-tap), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bipolar (H-bridge) vs unipolar (center-tap) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bipolar (H-bridge) vs unipolar (center-tap) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bipolar (H-bridge) vs unipolar (center-tap) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bipolar (H-bridge) vs unipolar (center-tap) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Pada akhir subbab, pembaca sanggup membedakan bipolar (H-bridge) vs unipolar (center-tap) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bipolar (H-bridge) vs unipolar (center-tap) sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — bipolar (H-bridge) vs unipolar (center-tap) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bipolar (H-bridge) vs unipolar (center-tap) diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bipolar (H-bridge) vs unipolar (center-tap) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bipolar (H-bridge) vs unipolar (center-tap) dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada bipolar (H-bridge) vs unipolar (center-tap), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bipolar (H-bridge) vs unipolar (center-tap) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bipolar (H-bridge) vs unipolar (center-tap) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bipolar (H-bridge) vs unipolar (center-tap) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bipolar (H-bridge) vs unipolar (center-tap) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bipolar (H-bridge) vs unipolar (center-tap) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung bipolar (H-bridge) vs unipolar (center-tap) pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bipolar (H-bridge) vs unipolar (center-tap) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — bipolar (H-bridge) vs unipolar (center-tap) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bipolar (H-bridge) vs unipolar (center-tap) bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bipolar (H-bridge) vs unipolar (center-tap) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap) diambil kasus yang memuat bipolar (H-bridge) vs unipolar (center-tap), lalu bipolar (H-bridge) vs unipolar (center-tap) dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bipolar (H-bridge) vs unipolar (center-tap) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bipolar (H-bridge) vs unipolar (center-tap) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap) dengan pakem microstepping menghaluskan langkah sampai ±0,1 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bipolar (H-bridge) vs unipolar (center-tap) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap) dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bipolar (H-bridge) vs unipolar (center-tap) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — bipolar (H-bridge) vs unipolar (center-tap) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bipolar (H-bridge) vs unipolar (center-tap) bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bipolar (H-bridge) vs unipolar (center-tap) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap) diambil kasus yang memuat bipolar (H-bridge) vs unipolar (center-tap), lalu bipolar (H-bridge) vs unipolar (center-tap) dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bipolar (H-bridge) vs unipolar (center-tap) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bipolar (H-bridge) vs unipolar (center-tap) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung bipolar (H-bridge) vs unipolar (center-tap)" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap) dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bipolar (H-bridge) vs unipolar (center-tap) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bipolar (H-bridge) vs unipolar (center-tap) dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bipolar (H-bridge) vs unipolar (center-tap) sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (bipolar (H-bridge) vs unipolar (center-tap)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bipolar (H-bridge) vs unipolar (center-tap) diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bipolar (H-bridge) vs unipolar (center-tap) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bipolar (H-bridge) vs unipolar (center-tap) dari awal sampai akhir: rumusan soal, penerapan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik pada bipolar (H-bridge) vs unipolar (center-tap), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bipolar (H-bridge) vs unipolar (center-tap) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bipolar (H-bridge) vs unipolar (center-tap) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap) untuk dipakai pada bab berikutnya, "Teknik analisis terkait driver A4988". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bipolar (H-bridge) vs unipolar (center-tap) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bipolar (H-bridge) vs unipolar (center-tap) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait driver A4988</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar driver A4988; Mekanisme driver A4988 langkah demi langkah; Penerapan driver A4988 pada kasus nyata; Batas keabsahan dan kegagalan model driver A4988. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait driver A4988 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar driver A4988</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan driver A4988 secara tepat dalam rangkaian teknik analisis terkait driver A4988. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil driver A4988 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait driver A4988</li>
    <li>Pokok hubungan dasar driver A4988 pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah driver A4988, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — driver A4988 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait driver A4988. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks driver A4988.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada driver A4988, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait driver A4988 yang memuat driver A4988: diketahui dan ditanyakan ditulis lebih dulu, pakem sensor Hall atau back-EMF membaca posisi rotor BLDC diterapkan pada driver A4988 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada driver A4988 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada driver A4988, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait driver A4988. Ruang subbab berikutnya ("Mekanisme driver A4988 langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, driver A4988 meletakkan bekal bagi seluruh rangkaian teknik analisis terkait driver A4988. Ke depan, hasilnya diteruskan ke "Mekanisme driver A4988 langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada driver A4988 ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (stepper standar 1,8 derajat per langkah; 0,9 setengah langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme driver A4988 langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan driver A4988 secara tepat dalam rangkaian teknik analisis terkait driver A4988. Pada akhir subbab, pembaca sanggup membedakan driver A4988 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait driver A4988.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme driver A4988 langkah demi langkah dalam teknik analisis terkait driver A4988</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah driver A4988, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (driver A4988) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait driver A4988 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks driver A4988.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada driver A4988, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait driver A4988 yang memuat driver A4988: diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada driver A4988 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada driver A4988 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada driver A4988, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait driver A4988. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar driver A4988") dan subbab berikutnya ("Penerapan driver A4988 pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar driver A4988" sebagai bekal masuk; tanpa bekal itu, driver A4988 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan driver A4988 pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada driver A4988 ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (microstepping menghaluskan langkah sampai ±0,1 derajat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan driver A4988 pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan driver A4988 secara tepat dalam rangkaian teknik analisis terkait driver A4988. Pada akhir subbab, pembaca sanggup membedakan driver A4988 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait driver A4988.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan driver A4988 pada kasus nyata dalam teknik analisis terkait driver A4988</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti driver A4988 sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Pembaca dikenalkan pada kosakata pokoknya — driver A4988 — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait driver A4988, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur driver A4988 diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi driver A4988 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus driver A4988 dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada driver A4988, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data driver A4988 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang driver A4988 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait driver A4988 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme driver A4988 langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model driver A4988") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme driver A4988 langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, driver A4988 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model driver A4988", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem servo berumpan balik encoder dengan kendali PID; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil driver A4988 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada driver A4988 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait driver A4988. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model driver A4988</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan driver A4988 secara tepat dalam rangkaian teknik analisis terkait driver A4988. Pada akhir subbab, pembaca sanggup membedakan driver A4988 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait driver A4988.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait driver A4988</li>
    <li>Pokok kegagalan model driver A4988 pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti driver A4988 sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — driver A4988 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait driver A4988. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur driver A4988 diringkas oleh pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi driver A4988 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus driver A4988 dari awal sampai akhir: rumusan soal, penerapan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik pada driver A4988, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data driver A4988 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang driver A4988 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait driver A4988 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan driver A4988 pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai driver A4988") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan driver A4988 pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, driver A4988 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai driver A4988", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem servo berumpan balik encoder dengan kendali PID; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil driver A4988 sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai driver A4988</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan driver A4988 secara tepat dalam rangkaian teknik analisis terkait driver A4988. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai driver A4988 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai driver A4988 dalam teknik analisis terkait driver A4988</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah driver A4988, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Pembaca dikenalkan pada kosakata pokoknya — driver A4988 — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait driver A4988, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks driver A4988.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada driver A4988, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait driver A4988 yang memuat driver A4988: diketahui dan ditanyakan ditulis lebih dulu, pakem microstepping menghaluskan langkah sampai ±0,1 derajat diterapkan pada driver A4988 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada driver A4988 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada driver A4988, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait driver A4988. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model driver A4988") dan subbab berikutnya ("Sejarah singkat pemahaman tentang driver A4988") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model driver A4988" sebagai bekal masuk; tanpa bekal itu, driver A4988 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang driver A4988", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada driver A4988 ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (servo berumpan balik encoder dengan kendali PID); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang driver A4988</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan driver A4988 secara tepat dalam rangkaian teknik analisis terkait driver A4988. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil driver A4988 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang driver A4988 dalam teknik analisis terkait driver A4988</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti driver A4988 sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — driver A4988 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait driver A4988. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur driver A4988 diringkas oleh pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi driver A4988 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus driver A4988 dari awal sampai akhir: rumusan soal, penerapan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah pada driver A4988, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data driver A4988 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang driver A4988 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait driver A4988. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai driver A4988") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam driver A4988") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai driver A4988" sebagai bekal masuk; tanpa bekal itu, driver A4988 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam driver A4988", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil driver A4988 sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam driver A4988</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan driver A4988 secara tepat dalam rangkaian teknik analisis terkait driver A4988. Pada akhir subbab, pembaca sanggup membedakan driver A4988 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait driver A4988.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam driver A4988 dalam teknik analisis terkait driver A4988</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: driver A4988 dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — sensor Hall atau back-EMF membaca posisi rotor BLDC. Unsur istilah yang menyusunnya (driver A4988) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait driver A4988 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada driver A4988 bertumpu pada pakem kelompok ini: servo berumpan balik encoder dengan kendali PID. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal driver A4988 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait driver A4988 diambil kasus yang memuat driver A4988, lalu driver A4988 dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data driver A4988 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga driver A4988 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait driver A4988. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang driver A4988") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang driver A4988" sebagai bekal masuk; tanpa bekal itu, driver A4988 kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait driver A4988 untuk dipakai pada bab berikutnya, "Keterkaitan torque curve dengan bahasan lain di buku ini". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan teknik analisis terkait driver A4988 dengan pakem microstepping menghaluskan langkah sampai ±0,1 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Keterkaitan torque curve dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian torque curve dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar torque curve; Batas keabsahan dan kegagalan model torque curve; Pertanyaan terbuka terkait torque curve. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan torque curve dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian torque curve dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian keterkaitan torque curve dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai torque curve — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian torque curve dalam keterkaitan torque curve dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah torque curve, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Unsur istilah yang menyusunnya (torque curve) diurai lebih dulu, sebab kekeliruan pada keterkaitan torque curve dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks torque curve.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada torque curve, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan torque curve dengan bahasan lain di buku ini yang memuat torque curve: diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada torque curve baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada torque curve diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada torque curve, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan torque curve dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, torque curve meletakkan bekal bagi seluruh rangkaian keterkaitan torque curve dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar torque curve", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian keterkaitan torque curve dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil torque curve dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan torque curve dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar torque curve pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: torque curve dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — torque curve — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan torque curve dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada torque curve bertumpu pada pakem kelompok ini: microstepping menghaluskan langkah sampai ±0,1 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal torque curve dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan torque curve dengan bahasan lain di buku ini diambil kasus yang memuat torque curve, lalu torque curve dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data torque curve dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga torque curve harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan torque curve dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian torque curve dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian torque curve dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model torque curve", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan torque curve dengan bahasan lain di buku ini dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada torque curve, kekeliruan khas pembaca adalah tertukar antara torque curve dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian keterkaitan torque curve dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan torque curve dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan torque curve dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan torque curve dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model torque curve pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: torque curve dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — sensor Hall atau back-EMF membaca posisi rotor BLDC. Istilah penyusunnya — torque curve — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan torque curve dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada torque curve bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal torque curve dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan torque curve dengan bahasan lain di buku ini diambil kasus yang memuat torque curve, lalu torque curve dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data torque curve dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga torque curve harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan torque curve dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar torque curve") dan subbab berikutnya ("Pertanyaan terbuka terkait torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar torque curve" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait torque curve", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan torque curve dengan bahasan lain di buku ini dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian keterkaitan torque curve dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai torque curve — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait torque curve dalam keterkaitan torque curve dengan bahasan lain di buku ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: torque curve dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — torque curve — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan torque curve dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada torque curve bertumpu pada pakem kelompok ini: servo berumpan balik encoder dengan kendali PID. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal torque curve dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan torque curve dengan bahasan lain di buku ini diambil kasus yang memuat torque curve, lalu torque curve dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data torque curve dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga torque curve harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan torque curve dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model torque curve") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model torque curve" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam torque curve", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan torque curve dengan bahasan lain di buku ini dengan pakem torsi tahan stepper unggul di bawah 300 rpm; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian keterkaitan torque curve dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil torque curve dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam torque curve dalam keterkaitan torque curve dengan bahasan lain di buku ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: torque curve dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (torque curve) diurai lebih dulu, sebab kekeliruan pada keterkaitan torque curve dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada torque curve bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal torque curve dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan torque curve dengan bahasan lain di buku ini diambil kasus yang memuat torque curve, lalu torque curve dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data torque curve dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga torque curve harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan torque curve dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait torque curve" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan torque curve dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan torque curve dengan bahasan lain di buku ini dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer; Mekanisme aplikasi CNC dan 3D printer langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi CNC dan 3D printer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi CNC — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi CNC dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi CNC dan 3D printer sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — aplikasi CNC; 3D printer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi CNC dan 3D printer diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi CNC dan 3D printer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi CNC dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada aplikasi CNC dan 3D printer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi CNC yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi CNC dan 3D printer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi CNC dan 3D printer meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi CNC dan 3D printer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi CNC dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok hubungan dasar aplikasi CNC pada subbab ini</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi CNC dan 3D printer, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi CNC; 3D printer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi CNC dan 3D printer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi CNC dan 3D printer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer yang memuat aplikasi CNC: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada aplikasi CNC dan 3D printer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi CNC diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi CNC dan 3D printer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi CNC dan 3D printer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi CNC dan 3D printer langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem torsi tahan stepper unggul di bawah 300 rpm dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi CNC dan 3D printer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (servo berumpan balik encoder dengan kendali PID); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi CNC dan 3D printer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi CNC — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi CNC dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi CNC dan 3D printer dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (aplikasi CNC; 3D printer) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi CNC dan 3D printer bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi CNC dan 3D printer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer diambil kasus yang memuat aplikasi CNC, lalu aplikasi CNC dan 3D printer dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi CNC dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi CNC dan 3D printer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer dengan pakem servo berumpan balik encoder dengan kendali PID; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi CNC dan 3D printer, kekeliruan khas pembaca adalah tertukar antara aplikasi CNC dan 3D printer, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Pada akhir subbab, pembaca sanggup membedakan aplikasi CNC dari 3D printer dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi CNC pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi CNC dan 3D printer sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Unsur istilah yang menyusunnya (aplikasi CNC; 3D printer) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi CNC dan 3D printer diringkas oleh pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi CNC dan 3D printer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi CNC dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada aplikasi CNC dan 3D printer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi CNC yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi CNC dan 3D printer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Mekanisme aplikasi CNC dan 3D printer langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi CNC dan 3D printer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi CNC dan 3D printer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi CNC tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi CNC dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi CNC dan 3D printer dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — BLDC berefisiensi 85-90% lewat komutasi elektronik. Unsur istilah yang menyusunnya (aplikasi CNC; 3D printer) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi CNC dan 3D printer bertumpu pada pakem kelompok ini: microstepping menghaluskan langkah sampai ±0,1 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi CNC dan 3D printer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer diambil kasus yang memuat aplikasi CNC, lalu aplikasi CNC dan 3D printer dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi CNC dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi CNC dan 3D printer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi CNC dan 3D printer" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami torque curve". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi CNC dan 3D printer, kekeliruan khas pembaca adalah tertukar antara aplikasi CNC dan 3D printer, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perbandingan pendekatan dalam memahami torque curve</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar torque curve; Mekanisme torque curve langkah demi langkah; Bukti, data, dan contoh pendukung torque curve; Pertanyaan terbuka terkait torque curve. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami torque curve sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian perbandingan pendekatan dalam memahami torque curve. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai torque curve — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami torque curve</li>
    <li>Pokok hubungan dasar torque curve pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah torque curve, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — torque curve — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami torque curve, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks torque curve.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada torque curve, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami torque curve yang memuat torque curve: diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada torque curve baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada torque curve diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada torque curve, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami torque curve dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme torque curve langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, torque curve meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami torque curve. Ke depan, hasilnya diteruskan ke "Mekanisme torque curve langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada torque curve ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (microstepping menghaluskan langkah sampai ±0,1 derajat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme torque curve langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian perbandingan pendekatan dalam memahami torque curve. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil torque curve dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme torque curve langkah demi langkah dalam perbandingan pendekatan dalam memahami torque curve</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti torque curve sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — torque curve — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami torque curve. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur torque curve diringkas oleh pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi torque curve pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus torque curve dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada torque curve, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data torque curve yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang torque curve dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami torque curve. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar torque curve") dan subbab berikutnya ("Bukti, data, dan contoh pendukung torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar torque curve" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung torque curve", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil torque curve sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada torque curve rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami torque curve. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian perbandingan pendekatan dalam memahami torque curve. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil torque curve dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami torque curve</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung torque curve pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah torque curve, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Unsur istilah yang menyusunnya (torque curve) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami torque curve umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks torque curve.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada torque curve, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami torque curve yang memuat torque curve: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada torque curve baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada torque curve diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada torque curve, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami torque curve. Ruang subbab sebelumnya ("Mekanisme torque curve langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme torque curve langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait torque curve", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem microstepping menghaluskan langkah sampai ±0,1 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian perbandingan pendekatan dalam memahami torque curve. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok torque curve tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait torque curve dalam perbandingan pendekatan dalam memahami torque curve</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: torque curve dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — torque curve — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami torque curve, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada torque curve bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal torque curve dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami torque curve diambil kasus yang memuat torque curve, lalu torque curve dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data torque curve dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga torque curve harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami torque curve. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung torque curve") dan subbab berikutnya ("Sejarah singkat pemahaman tentang torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung torque curve" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang torque curve", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami torque curve dengan pakem microstepping menghaluskan langkah sampai ±0,1 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian perbandingan pendekatan dalam memahami torque curve. Pada akhir subbab, pembaca sanggup membedakan torque curve dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami torque curve.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang torque curve dalam perbandingan pendekatan dalam memahami torque curve</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: torque curve dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — sensor Hall atau back-EMF membaca posisi rotor BLDC. Unsur istilah yang menyusunnya (torque curve) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami torque curve umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada torque curve bertumpu pada pakem kelompok ini: servo berumpan balik encoder dengan kendali PID. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal torque curve dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami torque curve diambil kasus yang memuat torque curve, lalu torque curve dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data torque curve dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga torque curve harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami torque curve dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait torque curve") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait torque curve" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan torque curve", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami torque curve dengan pakem torsi tahan stepper unggul di bawah 300 rpm; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian perbandingan pendekatan dalam memahami torque curve. Pada akhir subbab, pembaca sanggup membedakan torque curve dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami torque curve.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan torque curve dalam perbandingan pendekatan dalam memahami torque curve</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah torque curve, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — torque curve — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami torque curve, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks torque curve.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada torque curve, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami torque curve yang memuat torque curve: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada torque curve baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada torque curve diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada torque curve, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami torque curve dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang torque curve" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami torque curve untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi CNC dan 3D printer". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem torsi tahan stepper unggul di bawah 300 rpm dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada torque curve ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (microstepping menghaluskan langkah sampai ±0,1 derajat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Besaran dan hubungan kunci pada aplikasi CNC dan 3D printer</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini; Mekanisme aplikasi CNC dan 3D printer langkah demi langkah; Penerapan aplikasi CNC dan 3D printer pada kasus nyata; Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi CNC dan 3D printer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi CNC dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi CNC dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi CNC dan 3D printer dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (aplikasi CNC; 3D printer) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi CNC dan 3D printer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi CNC dan 3D printer bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi CNC dan 3D printer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi CNC dan 3D printer diambil kasus yang memuat aplikasi CNC, lalu aplikasi CNC dan 3D printer dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi CNC dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi CNC dan 3D printer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Ruang subbab berikutnya ("Mekanisme aplikasi CNC dan 3D printer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi CNC dan 3D printer meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi CNC dan 3D printer langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi CNC dan 3D printer dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi CNC dan 3D printer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Pada akhir subbab, pembaca sanggup membedakan aplikasi CNC dari 3D printer dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi CNC dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi CNC dan 3D printer dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — aplikasi CNC; 3D printer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi CNC dan 3D printer bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi CNC dan 3D printer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi CNC dan 3D printer diambil kasus yang memuat aplikasi CNC, lalu aplikasi CNC dan 3D printer dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi CNC dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi CNC dan 3D printer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi CNC dan 3D printer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi CNC dan 3D printer pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi CNC dan 3D printer dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi CNC dan 3D printer, kekeliruan khas pembaca adalah tertukar antara aplikasi CNC dan 3D printer, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi CNC dan 3D printer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi CNC tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi CNC dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada kasus nyata pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi CNC dan 3D printer, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Pembaca dikenalkan pada kosakata pokoknya — aplikasi CNC; 3D printer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi CNC dan 3D printer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi CNC dan 3D printer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi CNC dan 3D printer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi CNC dan 3D printer yang memuat aplikasi CNC: diketahui dan ditanyakan ditulis lebih dulu, pakem sensor Hall atau back-EMF membaca posisi rotor BLDC diterapkan pada aplikasi CNC dan 3D printer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi CNC diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi CNC dan 3D printer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Mekanisme aplikasi CNC dan 3D printer langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi CNC dan 3D printer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi CNC dan 3D printer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (servo berumpan balik encoder dengan kendali PID); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi CNC dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi CNC dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi CNC dan 3D printer dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi CNC; 3D printer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi CNC dan 3D printer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi CNC dan 3D printer bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi CNC dan 3D printer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi CNC dan 3D printer diambil kasus yang memuat aplikasi CNC, lalu aplikasi CNC dan 3D printer dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi CNC dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi CNC dan 3D printer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Penerapan aplikasi CNC dan 3D printer pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi CNC dan 3D printer pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi CNC dan 3D printer dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Pada akhir subbab, pembaca sanggup membedakan aplikasi CNC dari 3D printer dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi CNC dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi CNC dan 3D printer sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Pembaca dikenalkan pada kosakata pokoknya — aplikasi CNC; 3D printer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi CNC dan 3D printer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi CNC dan 3D printer diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi CNC dan 3D printer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi CNC dari awal sampai akhir: rumusan soal, penerapan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah pada aplikasi CNC dan 3D printer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi CNC yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi CNC dan 3D printer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi CNC dan 3D printer untuk dipakai pada bab berikutnya, "Studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi CNC dan 3D printer sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev); Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah; Batas keabsahan dan kegagalan model stepper motor (1.8°/step, 200 steps/rev); Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stepper motor (1.8°/step tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok hubungan dasar stepper motor (1.8°/step pada subbab ini</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti stepper motor (1.8°/step, 200 steps/rev) sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Istilah penyusunnya — stepper motor (1.8°/step; 200 steps/rev) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur stepper motor (1.8°/step, 200 steps/rev) diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi stepper motor (1.8°/step, 200 steps/rev) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus stepper motor (1.8°/step dari awal sampai akhir: rumusan soal, penerapan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik pada stepper motor (1.8°/step, 200 steps/rev), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data stepper motor (1.8°/step yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang stepper motor (1.8°/step, 200 steps/rev) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, stepper motor (1.8°/step, 200 steps/rev) meletakkan bekal bagi seluruh rangkaian studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem servo berumpan balik encoder dengan kendali PID; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil stepper motor (1.8°/step, 200 steps/rev) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada stepper motor (1.8°/step, 200 steps/rev) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stepper motor (1.8°/step tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme stepper motor (1.8°/step dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok 200 steps/rev) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stepper motor (1.8°/step, 200 steps/rev), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Istilah penyusunnya — stepper motor (1.8°/step; 200 steps/rev) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stepper motor (1.8°/step, 200 steps/rev).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata yang memuat stepper motor (1.8°/step: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada stepper motor (1.8°/step, 200 steps/rev) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stepper motor (1.8°/step diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada stepper motor (1.8°/step, 200 steps/rev) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (torsi tahan stepper unggul di bawah 300 rpm); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil stepper motor (1.8°/step dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok kegagalan model stepper motor (1.8°/step pada subbab ini</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stepper motor (1.8°/step, 200 steps/rev), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — stepper motor (1.8°/step; 200 steps/rev) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stepper motor (1.8°/step, 200 steps/rev).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata yang memuat stepper motor (1.8°/step: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada stepper motor (1.8°/step, 200 steps/rev) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stepper motor (1.8°/step diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stepper motor (1.8°/step tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai stepper motor (1.8°/step dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: stepper motor (1.8°/step, 200 steps/rev) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Unsur istilah yang menyusunnya (stepper motor (1.8°/step; 200 steps/rev)) diurai lebih dulu, sebab kekeliruan pada studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada stepper motor (1.8°/step, 200 steps/rev) bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal stepper motor (1.8°/step, 200 steps/rev) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata diambil kasus yang memuat stepper motor (1.8°/step, lalu stepper motor (1.8°/step, 200 steps/rev) dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data stepper motor (1.8°/step dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga stepper motor (1.8°/step, 200 steps/rev) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada stepper motor (1.8°/step, 200 steps/rev), kekeliruan khas pembaca adalah tertukar antara stepper motor (1.8°/step dan 200 steps/rev), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil stepper motor (1.8°/step dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang stepper motor (1.8°/step dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stepper motor (1.8°/step, 200 steps/rev), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Unsur istilah yang menyusunnya (stepper motor (1.8°/step; 200 steps/rev)) diurai lebih dulu, sebab kekeliruan pada studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stepper motor (1.8°/step, 200 steps/rev).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata yang memuat stepper motor (1.8°/step: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada stepper motor (1.8°/step, 200 steps/rev) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stepper motor (1.8°/step diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem microstepping menghaluskan langkah sampai ±0,1 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil stepper motor (1.8°/step dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan stepper motor (1.8°/step dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti stepper motor (1.8°/step, 200 steps/rev) sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — stepper motor (1.8°/step; 200 steps/rev) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur stepper motor (1.8°/step, 200 steps/rev) diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi stepper motor (1.8°/step, 200 steps/rev) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus stepper motor (1.8°/step dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan balik encoder dengan kendali PID pada stepper motor (1.8°/step, 200 steps/rev), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data stepper motor (1.8°/step yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang stepper motor (1.8°/step, 200 steps/rev) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil stepper motor (1.8°/step, 200 steps/rev) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada stepper motor (1.8°/step, 200 steps/rev) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil stepper motor (1.8°/step dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai stepper motor (1.8°/step dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: stepper motor (1.8°/step, 200 steps/rev) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Unsur istilah yang menyusunnya (stepper motor (1.8°/step; 200 steps/rev)) diurai lebih dulu, sebab kekeliruan pada studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada stepper motor (1.8°/step, 200 steps/rev) bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal stepper motor (1.8°/step, 200 steps/rev) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata diambil kasus yang memuat stepper motor (1.8°/step, lalu stepper motor (1.8°/step, 200 steps/rev) dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data stepper motor (1.8°/step dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga stepper motor (1.8°/step, 200 steps/rev) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi CNC dan 3D printer". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Batas keabsahan uraian tentang aplikasi CNC dan 3D printer</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer; Mekanisme aplikasi CNC dan 3D printer langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer; Sejarah singkat pemahaman tentang aplikasi CNC dan 3D printer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi CNC dan 3D printer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi CNC — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok hubungan dasar aplikasi CNC pada subbab ini</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi CNC dan 3D printer dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — aplikasi CNC; 3D printer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi CNC dan 3D printer bertumpu pada pakem kelompok ini: servo berumpan balik encoder dengan kendali PID. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi CNC dan 3D printer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi CNC dan 3D printer diambil kasus yang memuat aplikasi CNC, lalu aplikasi CNC dan 3D printer dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi CNC dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi CNC dan 3D printer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Ruang subbab berikutnya ("Mekanisme aplikasi CNC dan 3D printer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi CNC dan 3D printer meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi CNC dan 3D printer langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi CNC dan 3D printer dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi CNC dan 3D printer, kekeliruan khas pembaca adalah tertukar antara aplikasi CNC dan 3D printer, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi CNC dan 3D printer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi CNC tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi CNC dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer langkah demi langkah pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi CNC dan 3D printer dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Pembaca dikenalkan pada kosakata pokoknya — aplikasi CNC; 3D printer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi CNC dan 3D printer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi CNC dan 3D printer bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi CNC dan 3D printer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi CNC dan 3D printer diambil kasus yang memuat aplikasi CNC, lalu aplikasi CNC dan 3D printer dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi CNC dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi CNC dan 3D printer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi CNC dan 3D printer dengan pakem servo berumpan balik encoder dengan kendali PID; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi CNC dan 3D printer, kekeliruan khas pembaca adalah tertukar antara aplikasi CNC dan 3D printer, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Pada akhir subbab, pembaca sanggup membedakan aplikasi CNC dari 3D printer dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok kegagalan model aplikasi CNC pada subbab ini</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi CNC dan 3D printer dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — BLDC berefisiensi 85-90% lewat komutasi elektronik. Unsur istilah yang menyusunnya (aplikasi CNC; 3D printer) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi CNC dan 3D printer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi CNC dan 3D printer bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi CNC dan 3D printer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi CNC dan 3D printer diambil kasus yang memuat aplikasi CNC, lalu aplikasi CNC dan 3D printer dikerjakan mengikuti pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi CNC dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi CNC dan 3D printer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Mekanisme aplikasi CNC dan 3D printer langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi CNC dan 3D printer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi CNC dan 3D printer dengan pakem microstepping menghaluskan langkah sampai ±0,1 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi CNC dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi CNC dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi CNC dan 3D printer, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (aplikasi CNC; 3D printer) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi CNC dan 3D printer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi CNC dan 3D printer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi CNC dan 3D printer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi CNC dan 3D printer yang memuat aplikasi CNC: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada aplikasi CNC dan 3D printer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi CNC diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi CNC dan 3D printer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi CNC tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi CNC dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi CNC dan 3D printer sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Pembaca dikenalkan pada kosakata pokoknya — aplikasi CNC; 3D printer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi CNC dan 3D printer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi CNC dan 3D printer diringkas oleh pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi CNC dan 3D printer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi CNC dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada aplikasi CNC dan 3D printer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi CNC yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi CNC dan 3D printer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi CNC dan 3D printer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi CNC dan 3D printer" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi CNC dan 3D printer untuk dipakai pada bab berikutnya, "Aplikasi CNC dan 3D printer". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem torsi tahan stepper unggul di bawah 300 rpm; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi CNC dan 3D printer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi CNC dan 3D printer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem microstepping menghaluskan langkah sampai ±0,1 derajat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Aplikasi CNC dan 3D printer</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer; Penerapan aplikasi CNC dan 3D printer pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi CNC dan 3D printer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian aplikasi CNC dan 3D printer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi CNC dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi CNC dalam aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi CNC dan 3D printer dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Unsur istilah yang menyusunnya (aplikasi CNC; 3D printer) diurai lebih dulu, sebab kekeliruan pada aplikasi CNC dan 3D printer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi CNC dan 3D printer bertumpu pada pakem kelompok ini: microstepping menghaluskan langkah sampai ±0,1 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi CNC dan 3D printer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi CNC dan 3D printer diambil kasus yang memuat aplikasi CNC, lalu aplikasi CNC dan 3D printer dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi CNC dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi CNC dan 3D printer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi CNC dan 3D printer dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi CNC dan 3D printer meletakkan bekal bagi seluruh rangkaian aplikasi CNC dan 3D printer. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan aplikasi CNC dan 3D printer dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian aplikasi CNC dan 3D printer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi CNC dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi CNC dan 3D printer</li>
    <li>Pokok hubungan dasar aplikasi CNC pada subbab ini</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi CNC dan 3D printer sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Pembaca dikenalkan pada kosakata pokoknya — aplikasi CNC; 3D printer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi CNC dan 3D printer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi CNC dan 3D printer diringkas oleh pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi CNC dan 3D printer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi CNC dari awal sampai akhir: rumusan soal, penerapan pakem torsi tahan stepper unggul di bawah 300 rpm pada aplikasi CNC dan 3D printer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi CNC yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi CNC dan 3D printer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi CNC dan 3D printer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi CNC dan 3D printer pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi CNC dan 3D printer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi CNC dan 3D printer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi CNC dan 3D printer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi CNC dan 3D printer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian aplikasi CNC dan 3D printer. Pada akhir subbab, pembaca sanggup membedakan aplikasi CNC dari 3D printer dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi CNC dan 3D printer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi CNC dalam aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi CNC dan 3D printer sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Unsur istilah yang menyusunnya (aplikasi CNC; 3D printer) diurai lebih dulu, sebab kekeliruan pada aplikasi CNC dan 3D printer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi CNC dan 3D printer diringkas oleh pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi CNC dan 3D printer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi CNC dari awal sampai akhir: rumusan soal, penerapan pakem torsi tahan stepper unggul di bawah 300 rpm pada aplikasi CNC dan 3D printer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi CNC yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi CNC dan 3D printer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem servo berumpan balik encoder dengan kendali PID; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi CNC dan 3D printer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi CNC dan 3D printer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi CNC dan 3D printer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian aplikasi CNC dan 3D printer. Pada akhir subbab, pembaca sanggup membedakan aplikasi CNC dari 3D printer dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi CNC dan 3D printer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam aplikasi CNC dan 3D printer</li>
    <li>Pokok kegagalan model aplikasi CNC pada subbab ini</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi CNC dan 3D printer sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Unsur istilah yang menyusunnya (aplikasi CNC; 3D printer) diurai lebih dulu, sebab kekeliruan pada aplikasi CNC dan 3D printer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi CNC dan 3D printer diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi CNC dan 3D printer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi CNC dari awal sampai akhir: rumusan soal, penerapan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik pada aplikasi CNC dan 3D printer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi CNC yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi CNC dan 3D printer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi CNC dan 3D printer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi CNC dan 3D printer pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi CNC dan 3D printer pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi CNC dan 3D printer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian aplikasi CNC dan 3D printer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi CNC dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi CNC dalam aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi CNC dan 3D printer dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Pembaca dikenalkan pada kosakata pokoknya — aplikasi CNC; 3D printer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi CNC dan 3D printer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi CNC dan 3D printer bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi CNC dan 3D printer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi CNC dan 3D printer diambil kasus yang memuat aplikasi CNC, lalu aplikasi CNC dan 3D printer dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi CNC dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi CNC dan 3D printer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi CNC dan 3D printer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan aplikasi CNC dan 3D printer dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian aplikasi CNC dan 3D printer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi CNC tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi CNC dalam aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi CNC dan 3D printer, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — aplikasi CNC; 3D printer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi CNC dan 3D printer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi CNC dan 3D printer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi CNC dan 3D printer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi CNC dan 3D printer yang memuat aplikasi CNC: diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada aplikasi CNC dan 3D printer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi CNC diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi CNC dan 3D printer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi CNC dan 3D printer untuk dipakai pada bab berikutnya, "Model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem microstepping menghaluskan langkah sampai ±0,1 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev); Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah; Bukti, data, dan contoh pendukung stepper motor (1.8°/step, 200 steps/rev); Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stepper motor (1.8°/step tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok hubungan dasar stepper motor (1.8°/step pada subbab ini</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti stepper motor (1.8°/step, 200 steps/rev) sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Unsur istilah yang menyusunnya (stepper motor (1.8°/step; 200 steps/rev)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur stepper motor (1.8°/step, 200 steps/rev) diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi stepper motor (1.8°/step, 200 steps/rev) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus stepper motor (1.8°/step dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada stepper motor (1.8°/step, 200 steps/rev), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data stepper motor (1.8°/step yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang stepper motor (1.8°/step, 200 steps/rev) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Ruang subbab berikutnya ("Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, stepper motor (1.8°/step, 200 steps/rev) meletakkan bekal bagi seluruh rangkaian model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Ke depan, hasilnya diteruskan ke "Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil stepper motor (1.8°/step, 200 steps/rev) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada stepper motor (1.8°/step, 200 steps/rev) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai stepper motor (1.8°/step — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme stepper motor (1.8°/step dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: stepper motor (1.8°/step, 200 steps/rev) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Pembaca dikenalkan pada kosakata pokoknya — stepper motor (1.8°/step; 200 steps/rev) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk stepper motor (1.8°/step, 200 steps/rev), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada stepper motor (1.8°/step, 200 steps/rev) bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal stepper motor (1.8°/step, 200 steps/rev) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) diambil kasus yang memuat stepper motor (1.8°/step, lalu stepper motor (1.8°/step, 200 steps/rev) dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data stepper motor (1.8°/step dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga stepper motor (1.8°/step, 200 steps/rev) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) dengan pakem microstepping menghaluskan langkah sampai ±0,1 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada stepper motor (1.8°/step, 200 steps/rev), kekeliruan khas pembaca adalah tertukar antara stepper motor (1.8°/step dan 200 steps/rev), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Pada akhir subbab, pembaca sanggup membedakan stepper motor (1.8°/step dari 200 steps/rev) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung stepper motor (1.8°/step pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stepper motor (1.8°/step, 200 steps/rev), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — stepper motor (1.8°/step; 200 steps/rev) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stepper motor (1.8°/step, 200 steps/rev).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) yang memuat stepper motor (1.8°/step: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada stepper motor (1.8°/step, 200 steps/rev) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stepper motor (1.8°/step diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem microstepping menghaluskan langkah sampai ±0,1 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai stepper motor (1.8°/step — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai stepper motor (1.8°/step dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stepper motor (1.8°/step, 200 steps/rev), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — stepper motor (1.8°/step; 200 steps/rev) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk stepper motor (1.8°/step, 200 steps/rev), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stepper motor (1.8°/step, 200 steps/rev).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) yang memuat stepper motor (1.8°/step: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada stepper motor (1.8°/step, 200 steps/rev) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stepper motor (1.8°/step diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stepper motor (1.8°/step, 200 steps/rev), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada stepper motor (1.8°/step, 200 steps/rev) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (torsi tahan stepper unggul di bawah 300 rpm); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stepper motor (1.8°/step tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam stepper motor (1.8°/step dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: stepper motor (1.8°/step, 200 steps/rev) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Unsur istilah yang menyusunnya (stepper motor (1.8°/step; 200 steps/rev)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada stepper motor (1.8°/step, 200 steps/rev) bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal stepper motor (1.8°/step, 200 steps/rev) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) diambil kasus yang memuat stepper motor (1.8°/step, lalu stepper motor (1.8°/step, 200 steps/rev) dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data stepper motor (1.8°/step dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga stepper motor (1.8°/step, 200 steps/rev) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stepper motor (1.8°/step, 200 steps/rev) secara tepat dalam rangkaian model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stepper motor (1.8°/step tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai stepper motor (1.8°/step dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: stepper motor (1.8°/step, 200 steps/rev) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — stepper motor (1.8°/step; 200 steps/rev) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk stepper motor (1.8°/step, 200 steps/rev), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada stepper motor (1.8°/step, 200 steps/rev) bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal stepper motor (1.8°/step, 200 steps/rev) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) diambil kasus yang memuat stepper motor (1.8°/step, lalu stepper motor (1.8°/step, 200 steps/rev) dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data stepper motor (1.8°/step dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga stepper motor (1.8°/step, 200 steps/rev) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam stepper motor (1.8°/step, 200 steps/rev)" sebagai bekal masuk; tanpa bekal itu, stepper motor (1.8°/step, 200 steps/rev) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami microstepping". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Perbandingan pendekatan dalam memahami microstepping</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar microstepping; Penerapan microstepping pada kasus nyata; Salah tafsir yang lazim mengenai microstepping; Pertanyaan terbuka terkait microstepping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami microstepping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian perbandingan pendekatan dalam memahami microstepping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai microstepping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami microstepping</li>
    <li>Pokok hubungan dasar microstepping pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah microstepping, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — microstepping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami microstepping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks microstepping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada microstepping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami microstepping yang memuat microstepping: diketahui dan ditanyakan ditulis lebih dulu, pakem sensor Hall atau back-EMF membaca posisi rotor BLDC diterapkan pada microstepping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada microstepping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada microstepping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan microstepping pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, microstepping meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami microstepping. Ke depan, hasilnya diteruskan ke "Penerapan microstepping pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada microstepping ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (torsi tahan stepper unggul di bawah 300 rpm); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan microstepping pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian perbandingan pendekatan dalam memahami microstepping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil microstepping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan microstepping pada kasus nyata dalam perbandingan pendekatan dalam memahami microstepping</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: microstepping dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (microstepping) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami microstepping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada microstepping bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal microstepping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami microstepping diambil kasus yang memuat microstepping, lalu microstepping dikerjakan mengikuti pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data microstepping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga microstepping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar microstepping") dan subbab berikutnya ("Salah tafsir yang lazim mengenai microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami microstepping dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada microstepping, kekeliruan khas pembaca adalah tertukar antara microstepping dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian perbandingan pendekatan dalam memahami microstepping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai microstepping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai microstepping dalam perbandingan pendekatan dalam memahami microstepping</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: microstepping dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Pembaca dikenalkan pada kosakata pokoknya — microstepping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami microstepping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada microstepping bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal microstepping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami microstepping diambil kasus yang memuat microstepping, lalu microstepping dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data microstepping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga microstepping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami microstepping. Ruang subbab sebelumnya ("Penerapan microstepping pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan microstepping pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami microstepping dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada microstepping, kekeliruan khas pembaca adalah tertukar antara microstepping dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian perbandingan pendekatan dalam memahami microstepping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil microstepping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait microstepping dalam perbandingan pendekatan dalam memahami microstepping</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah microstepping, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (microstepping) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami microstepping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks microstepping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada microstepping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami microstepping yang memuat microstepping: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada microstepping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada microstepping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada microstepping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai microstepping") dan subbab berikutnya ("Sejarah singkat pemahaman tentang microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian perbandingan pendekatan dalam memahami microstepping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil microstepping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang microstepping dalam perbandingan pendekatan dalam memahami microstepping</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah microstepping, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Pembaca dikenalkan pada kosakata pokoknya — microstepping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami microstepping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks microstepping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada microstepping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami microstepping yang memuat microstepping: diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada microstepping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada microstepping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada microstepping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait microstepping") dan subbab berikutnya ("Sintesis sementara mengenai microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian perbandingan pendekatan dalam memahami microstepping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok microstepping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai microstepping dalam perbandingan pendekatan dalam memahami microstepping</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: microstepping dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Pembaca dikenalkan pada kosakata pokoknya — microstepping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami microstepping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada microstepping bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal microstepping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami microstepping diambil kasus yang memuat microstepping, lalu microstepping dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data microstepping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga microstepping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami microstepping untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang microstepping". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami microstepping dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Batas keabsahan uraian tentang microstepping</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar microstepping; Mekanisme microstepping langkah demi langkah; Bukti, data, dan contoh pendukung microstepping; Batas keabsahan dan kegagalan model microstepping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang microstepping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian batas keabsahan uraian tentang microstepping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok microstepping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang microstepping</li>
    <li>Pokok hubungan dasar microstepping pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti microstepping sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Pembaca dikenalkan pada kosakata pokoknya — microstepping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang microstepping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur microstepping diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi microstepping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus microstepping dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan balik encoder dengan kendali PID pada microstepping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data microstepping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang microstepping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme microstepping langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, microstepping meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang microstepping. Ke depan, hasilnya diteruskan ke "Mekanisme microstepping langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem torsi tahan stepper unggul di bawah 300 rpm; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil microstepping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada microstepping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang microstepping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme microstepping langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian batas keabsahan uraian tentang microstepping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai microstepping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme microstepping langkah demi langkah dalam batas keabsahan uraian tentang microstepping</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah microstepping, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (microstepping) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang microstepping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks microstepping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada microstepping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang microstepping yang memuat microstepping: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada microstepping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada microstepping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada microstepping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang microstepping. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar microstepping") dan subbab berikutnya ("Bukti, data, dan contoh pendukung microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada microstepping ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (servo berumpan balik encoder dengan kendali PID); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian batas keabsahan uraian tentang microstepping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai microstepping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang microstepping</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung microstepping pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: microstepping dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Pembaca dikenalkan pada kosakata pokoknya — microstepping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang microstepping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada microstepping bertumpu pada pakem kelompok ini: servo berumpan balik encoder dengan kendali PID. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal microstepping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang microstepping diambil kasus yang memuat microstepping, lalu microstepping dikerjakan mengikuti pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data microstepping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga microstepping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang microstepping. Ruang subbab sebelumnya ("Mekanisme microstepping langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme microstepping langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang microstepping dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian batas keabsahan uraian tentang microstepping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok microstepping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang microstepping</li>
    <li>Pokok kegagalan model microstepping pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti microstepping sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (microstepping) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang microstepping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur microstepping diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi microstepping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus microstepping dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan balik encoder dengan kendali PID pada microstepping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data microstepping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang microstepping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang microstepping. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung microstepping") dan subbab berikutnya ("Pertanyaan terbuka terkait microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil microstepping sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian batas keabsahan uraian tentang microstepping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil microstepping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait microstepping dalam batas keabsahan uraian tentang microstepping</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: microstepping dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Pembaca dikenalkan pada kosakata pokoknya — microstepping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang microstepping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada microstepping bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal microstepping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang microstepping diambil kasus yang memuat microstepping, lalu microstepping dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data microstepping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga microstepping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang microstepping. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model microstepping") dan subbab berikutnya ("Sejarah singkat pemahaman tentang microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang microstepping dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian batas keabsahan uraian tentang microstepping. Pada akhir subbab, pembaca sanggup membedakan microstepping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang microstepping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang microstepping dalam batas keabsahan uraian tentang microstepping</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: microstepping dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — microstepping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang microstepping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada microstepping bertumpu pada pakem kelompok ini: servo berumpan balik encoder dengan kendali PID. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal microstepping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang microstepping diambil kasus yang memuat microstepping, lalu microstepping dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data microstepping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga microstepping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait microstepping") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang microstepping dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian batas keabsahan uraian tentang microstepping. Pada akhir subbab, pembaca sanggup membedakan microstepping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang microstepping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam microstepping dalam batas keabsahan uraian tentang microstepping</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: microstepping dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (microstepping) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang microstepping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada microstepping bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal microstepping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang microstepping diambil kasus yang memuat microstepping, lalu microstepping dikerjakan mengikuti pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data microstepping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga microstepping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang microstepping. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang microstepping untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang microstepping dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap); Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah; Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bipolar (H-bridge) vs unipolar (center-tap) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bipolar (H-bridge) vs unipolar (center-tap) dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bipolar (H-bridge) vs unipolar (center-tap) sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — bipolar (H-bridge) vs unipolar (center-tap) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bipolar (H-bridge) vs unipolar (center-tap) diringkas oleh pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bipolar (H-bridge) vs unipolar (center-tap) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bipolar (H-bridge) vs unipolar (center-tap) dari awal sampai akhir: rumusan soal, penerapan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik pada bipolar (H-bridge) vs unipolar (center-tap), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bipolar (H-bridge) vs unipolar (center-tap) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bipolar (H-bridge) vs unipolar (center-tap) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bipolar (H-bridge) vs unipolar (center-tap) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bipolar (H-bridge) vs unipolar (center-tap) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Pada akhir subbab, pembaca sanggup membedakan bipolar (H-bridge) vs unipolar (center-tap) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Pokok hubungan dasar bipolar (H-bridge) vs unipolar (center-tap) pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bipolar (H-bridge) vs unipolar (center-tap) sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Unsur istilah yang menyusunnya (bipolar (H-bridge) vs unipolar (center-tap)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bipolar (H-bridge) vs unipolar (center-tap) diringkas oleh pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bipolar (H-bridge) vs unipolar (center-tap) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bipolar (H-bridge) vs unipolar (center-tap) dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada bipolar (H-bridge) vs unipolar (center-tap), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bipolar (H-bridge) vs unipolar (center-tap) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bipolar (H-bridge) vs unipolar (center-tap) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bipolar (H-bridge) vs unipolar (center-tap) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bipolar (H-bridge) vs unipolar (center-tap) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem servo berumpan balik encoder dengan kendali PID, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bipolar (H-bridge) vs unipolar (center-tap) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bipolar (H-bridge) vs unipolar (center-tap), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Unsur istilah yang menyusunnya (bipolar (H-bridge) vs unipolar (center-tap)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bipolar (H-bridge) vs unipolar (center-tap).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bipolar (H-bridge) vs unipolar (center-tap), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap) yang memuat bipolar (H-bridge) vs unipolar (center-tap): diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada bipolar (H-bridge) vs unipolar (center-tap) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bipolar (H-bridge) vs unipolar (center-tap) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bipolar (H-bridge) vs unipolar (center-tap), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bipolar (H-bridge) vs unipolar (center-tap) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (microstepping menghaluskan langkah sampai ±0,1 derajat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bipolar (H-bridge) vs unipolar (center-tap) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Pokok kegagalan model bipolar (H-bridge) vs unipolar (center-tap) pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bipolar (H-bridge) vs unipolar (center-tap) sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Pembaca dikenalkan pada kosakata pokoknya — bipolar (H-bridge) vs unipolar (center-tap) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bipolar (H-bridge) vs unipolar (center-tap) diringkas oleh pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bipolar (H-bridge) vs unipolar (center-tap) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bipolar (H-bridge) vs unipolar (center-tap) dari awal sampai akhir: rumusan soal, penerapan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah pada bipolar (H-bridge) vs unipolar (center-tap), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bipolar (H-bridge) vs unipolar (center-tap) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bipolar (H-bridge) vs unipolar (center-tap) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem servo berumpan balik encoder dengan kendali PID; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bipolar (H-bridge) vs unipolar (center-tap) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bipolar (H-bridge) vs unipolar (center-tap) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap) dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bipolar (H-bridge) vs unipolar (center-tap), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Istilah penyusunnya — bipolar (H-bridge) vs unipolar (center-tap) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bipolar (H-bridge) vs unipolar (center-tap).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bipolar (H-bridge) vs unipolar (center-tap), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap) yang memuat bipolar (H-bridge) vs unipolar (center-tap): diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada bipolar (H-bridge) vs unipolar (center-tap) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bipolar (H-bridge) vs unipolar (center-tap) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bipolar (H-bridge) vs unipolar (center-tap), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bipolar (H-bridge) vs unipolar (center-tap) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap) dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bipolar (H-bridge) vs unipolar (center-tap) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — BLDC berefisiensi 85-90% lewat komutasi elektronik. Istilah penyusunnya — bipolar (H-bridge) vs unipolar (center-tap) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bipolar (H-bridge) vs unipolar (center-tap) bertumpu pada pakem kelompok ini: microstepping menghaluskan langkah sampai ±0,1 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bipolar (H-bridge) vs unipolar (center-tap) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap) diambil kasus yang memuat bipolar (H-bridge) vs unipolar (center-tap), lalu bipolar (H-bridge) vs unipolar (center-tap) dikerjakan mengikuti pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bipolar (H-bridge) vs unipolar (center-tap) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bipolar (H-bridge) vs unipolar (center-tap) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap) dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bipolar (H-bridge) vs unipolar (center-tap) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap) dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bipolar (H-bridge) vs unipolar (center-tap) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (bipolar (H-bridge) vs unipolar (center-tap)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bipolar (H-bridge) vs unipolar (center-tap) bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bipolar (H-bridge) vs unipolar (center-tap) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap) diambil kasus yang memuat bipolar (H-bridge) vs unipolar (center-tap), lalu bipolar (H-bridge) vs unipolar (center-tap) dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bipolar (H-bridge) vs unipolar (center-tap) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bipolar (H-bridge) vs unipolar (center-tap) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap) untuk dipakai pada bab berikutnya, "Torque curve". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap) dengan pakem torsi tahan stepper unggul di bawah 300 rpm; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Torque curve</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui batas keabsahan dan kegagalan model torque curve; Salah tafsir yang lazim mengenai torque curve; Sejarah singkat pemahaman tentang torque curve; Perbandingan dengan pendekatan lain dalam torque curve. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan torque curve sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian torque curve. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok torque curve tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam torque curve</li>
    <li>Pokok kegagalan model torque curve pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: torque curve dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (torque curve) diurai lebih dulu, sebab kekeliruan pada torque curve umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada torque curve bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal torque curve dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi torque curve diambil kasus yang memuat torque curve, lalu torque curve dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data torque curve dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga torque curve harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam torque curve. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, torque curve meletakkan bekal bagi seluruh rangkaian torque curve. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai torque curve", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan torque curve dengan pakem microstepping menghaluskan langkah sampai ±0,1 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian torque curve. Pada akhir subbab, pembaca sanggup membedakan torque curve dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam torque curve.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai torque curve dalam torque curve</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: torque curve dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — torque curve — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam torque curve. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada torque curve bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal torque curve dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi torque curve diambil kasus yang memuat torque curve, lalu torque curve dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data torque curve dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga torque curve harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam torque curve. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model torque curve") dan subbab berikutnya ("Sejarah singkat pemahaman tentang torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model torque curve" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang torque curve", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan torque curve dengan pakem torsi tahan stepper unggul di bawah 300 rpm; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada torque curve, kekeliruan khas pembaca adalah tertukar antara torque curve dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian torque curve. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok torque curve tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang torque curve dalam torque curve</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah torque curve, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (torque curve) diurai lebih dulu, sebab kekeliruan pada torque curve umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks torque curve.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada torque curve, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang torque curve yang memuat torque curve: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada torque curve baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada torque curve diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada torque curve, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini torque curve dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai torque curve") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai torque curve" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam torque curve", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem torsi tahan stepper unggul di bawah 300 rpm dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian torque curve. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai torque curve — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam torque curve dalam torque curve</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti torque curve sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Pembaca dikenalkan pada kosakata pokoknya — torque curve — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di torque curve, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur torque curve diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi torque curve pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus torque curve dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada torque curve, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data torque curve yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang torque curve dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam torque curve. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang torque curve") dan subbab berikutnya ("Sintesis sementara mengenai torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang torque curve" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai torque curve", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil torque curve sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan torque curve secara tepat dalam rangkaian torque curve. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai torque curve — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai torque curve dalam torque curve</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: torque curve dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — torque curve — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam torque curve. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada torque curve bertumpu pada pakem kelompok ini: microstepping menghaluskan langkah sampai ±0,1 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal torque curve dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi torque curve diambil kasus yang memuat torque curve, lalu torque curve dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data torque curve dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga torque curve harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam torque curve. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam torque curve" sebagai bekal masuk; tanpa bekal itu, torque curve kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal torque curve untuk dipakai pada bab berikutnya, "Keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan torque curve dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap); Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap); Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap); Perbandingan dengan pendekatan lain dalam bipolar (H-bridge) vs unipolar (center-tap). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan bipolar (H-bridge) vs unipolar (center-tap) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model bipolar (H-bridge) vs unipolar (center-tap) pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bipolar (H-bridge) vs unipolar (center-tap) sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Pembaca dikenalkan pada kosakata pokoknya — bipolar (H-bridge) vs unipolar (center-tap) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bipolar (H-bridge) vs unipolar (center-tap) diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bipolar (H-bridge) vs unipolar (center-tap) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bipolar (H-bridge) vs unipolar (center-tap) dari awal sampai akhir: rumusan soal, penerapan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah pada bipolar (H-bridge) vs unipolar (center-tap), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bipolar (H-bridge) vs unipolar (center-tap) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bipolar (H-bridge) vs unipolar (center-tap) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bipolar (H-bridge) vs unipolar (center-tap) meletakkan bekal bagi seluruh rangkaian keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bipolar (H-bridge) vs unipolar (center-tap) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bipolar (H-bridge) vs unipolar (center-tap) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap) dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bipolar (H-bridge) vs unipolar (center-tap) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Pembaca dikenalkan pada kosakata pokoknya — bipolar (H-bridge) vs unipolar (center-tap) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bipolar (H-bridge) vs unipolar (center-tap) bertumpu pada pakem kelompok ini: microstepping menghaluskan langkah sampai ±0,1 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bipolar (H-bridge) vs unipolar (center-tap) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini diambil kasus yang memuat bipolar (H-bridge) vs unipolar (center-tap), lalu bipolar (H-bridge) vs unipolar (center-tap) dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bipolar (H-bridge) vs unipolar (center-tap) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bipolar (H-bridge) vs unipolar (center-tap) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini dengan pakem servo berumpan balik encoder dengan kendali PID; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bipolar (H-bridge) vs unipolar (center-tap) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap) dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bipolar (H-bridge) vs unipolar (center-tap) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — bipolar (H-bridge) vs unipolar (center-tap) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bipolar (H-bridge) vs unipolar (center-tap) bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bipolar (H-bridge) vs unipolar (center-tap) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini diambil kasus yang memuat bipolar (H-bridge) vs unipolar (center-tap), lalu bipolar (H-bridge) vs unipolar (center-tap) dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bipolar (H-bridge) vs unipolar (center-tap) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bipolar (H-bridge) vs unipolar (center-tap) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bipolar (H-bridge) vs unipolar (center-tap) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam bipolar (H-bridge) vs unipolar (center-tap) dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bipolar (H-bridge) vs unipolar (center-tap), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — bipolar (H-bridge) vs unipolar (center-tap) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bipolar (H-bridge) vs unipolar (center-tap).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bipolar (H-bridge) vs unipolar (center-tap), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini yang memuat bipolar (H-bridge) vs unipolar (center-tap): diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada bipolar (H-bridge) vs unipolar (center-tap) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bipolar (H-bridge) vs unipolar (center-tap) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bipolar (H-bridge) vs unipolar (center-tap), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bipolar (H-bridge) vs unipolar (center-tap) secara tepat dalam rangkaian keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan bipolar (H-bridge) vs unipolar (center-tap) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap) dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bipolar (H-bridge) vs unipolar (center-tap), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Pembaca dikenalkan pada kosakata pokoknya — bipolar (H-bridge) vs unipolar (center-tap) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bipolar (H-bridge) vs unipolar (center-tap).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bipolar (H-bridge) vs unipolar (center-tap), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini yang memuat bipolar (H-bridge) vs unipolar (center-tap): diketahui dan ditanyakan ditulis lebih dulu, pakem microstepping menghaluskan langkah sampai ±0,1 derajat diterapkan pada bipolar (H-bridge) vs unipolar (center-tap) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bipolar (H-bridge) vs unipolar (center-tap) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bipolar (H-bridge) vs unipolar (center-tap), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam bipolar (H-bridge) vs unipolar (center-tap)" sebagai bekal masuk; tanpa bekal itu, bipolar (H-bridge) vs unipolar (center-tap) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang microstepping". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem servo berumpan balik encoder dengan kendali PID dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sejarah perkembangan pemahaman tentang microstepping</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui bukti, data, dan contoh pendukung microstepping; Penerapan microstepping pada kasus nyata; Batas keabsahan dan kegagalan model microstepping; Sejarah singkat pemahaman tentang microstepping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang microstepping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang microstepping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok microstepping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang microstepping</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung microstepping pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah microstepping, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (microstepping) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang microstepping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks microstepping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada microstepping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang microstepping yang memuat microstepping: diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada microstepping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada microstepping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada microstepping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang microstepping. Ruang subbab berikutnya ("Penerapan microstepping pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, microstepping meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang microstepping. Ke depan, hasilnya diteruskan ke "Penerapan microstepping pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan microstepping pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang microstepping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai microstepping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan microstepping pada kasus nyata dalam sejarah perkembangan pemahaman tentang microstepping</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti microstepping sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — microstepping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang microstepping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur microstepping diringkas oleh pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi microstepping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus microstepping dari awal sampai akhir: rumusan soal, penerapan pakem torsi tahan stepper unggul di bawah 300 rpm pada microstepping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data microstepping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang microstepping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang microstepping. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung microstepping") dan subbab berikutnya ("Batas keabsahan dan kegagalan model microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil microstepping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada microstepping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang microstepping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang microstepping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok microstepping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang microstepping</li>
    <li>Pokok kegagalan model microstepping pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: microstepping dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — microstepping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang microstepping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada microstepping bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal microstepping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang microstepping diambil kasus yang memuat microstepping, lalu microstepping dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data microstepping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga microstepping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan microstepping pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan microstepping pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang microstepping dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang microstepping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai microstepping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang microstepping dalam sejarah perkembangan pemahaman tentang microstepping</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti microstepping sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (microstepping) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang microstepping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur microstepping diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi microstepping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus microstepping dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada microstepping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data microstepping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang microstepping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang microstepping. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model microstepping") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem torsi tahan stepper unggul di bawah 300 rpm; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil microstepping sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang microstepping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai microstepping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam microstepping dalam sejarah perkembangan pemahaman tentang microstepping</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah microstepping, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — microstepping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang microstepping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks microstepping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada microstepping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang microstepping yang memuat microstepping: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada microstepping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada microstepping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada microstepping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang microstepping. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang microstepping") dan subbab berikutnya ("Sintesis sementara mengenai microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai microstepping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan microstepping secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang microstepping. Pada akhir subbab, pembaca sanggup membedakan microstepping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang microstepping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai microstepping dalam sejarah perkembangan pemahaman tentang microstepping</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: microstepping dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (microstepping) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang microstepping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada microstepping bertumpu pada pakem kelompok ini: servo berumpan balik encoder dengan kendali PID. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal microstepping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang microstepping diambil kasus yang memuat microstepping, lalu microstepping dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data microstepping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga microstepping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang microstepping. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam microstepping" sebagai bekal masuk; tanpa bekal itu, microstepping kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang microstepping untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi CNC dan 3D printer pada sistem nyata". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang microstepping dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi kasus: aplikasi CNC dan 3D printer pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer; Penerapan aplikasi CNC dan 3D printer pada kasus nyata; Pertanyaan terbuka terkait aplikasi CNC dan 3D printer; Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi CNC dan 3D printer pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi CNC dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata</li>
    <li>Pokok hubungan dasar aplikasi CNC pada subbab ini</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi CNC dan 3D printer dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — BLDC berefisiensi 85-90% lewat komutasi elektronik. Istilah penyusunnya — aplikasi CNC; 3D printer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi CNC dan 3D printer bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi CNC dan 3D printer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi CNC dan 3D printer pada sistem nyata diambil kasus yang memuat aplikasi CNC, lalu aplikasi CNC dan 3D printer dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi CNC dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi CNC dan 3D printer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Ruang subbab berikutnya ("Penerapan aplikasi CNC dan 3D printer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi CNC dan 3D printer meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi CNC dan 3D printer pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi CNC dan 3D printer pada sistem nyata dengan pakem torsi tahan stepper unggul di bawah 300 rpm; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi CNC dan 3D printer, kekeliruan khas pembaca adalah tertukar antara aplikasi CNC dan 3D printer, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi CNC dan 3D printer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi CNC tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi CNC dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata</li>
    <li>Pokok 3D printer pada kasus nyata pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi CNC dan 3D printer, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Pembaca dikenalkan pada kosakata pokoknya — aplikasi CNC; 3D printer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi CNC dan 3D printer pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi CNC dan 3D printer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi CNC dan 3D printer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi CNC dan 3D printer pada sistem nyata yang memuat aplikasi CNC: diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada aplikasi CNC dan 3D printer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi CNC diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi CNC dan 3D printer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi CNC dan 3D printer pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem servo berumpan balik encoder dengan kendali PID dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi CNC dan 3D printer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sensor Hall atau back-EMF membaca posisi rotor BLDC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi CNC dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi CNC dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi CNC dan 3D printer sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — aplikasi CNC; 3D printer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi CNC dan 3D printer diringkas oleh pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi CNC dan 3D printer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi CNC dari awal sampai akhir: rumusan soal, penerapan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah pada aplikasi CNC dan 3D printer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi CNC yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi CNC dan 3D printer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Ruang subbab sebelumnya ("Penerapan aplikasi CNC dan 3D printer pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi CNC dan 3D printer pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi CNC dan 3D printer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi CNC dari 3D printer dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi CNC dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi CNC dan 3D printer, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Unsur istilah yang menyusunnya (aplikasi CNC; 3D printer) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi CNC dan 3D printer pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi CNC dan 3D printer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi CNC dan 3D printer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi CNC dan 3D printer pada sistem nyata yang memuat aplikasi CNC: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada aplikasi CNC dan 3D printer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi CNC diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi CNC dan 3D printer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi CNC dan 3D printer") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi CNC dan 3D printer" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi CNC dan 3D printer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem torsi tahan stepper unggul di bawah 300 rpm dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi CNC dan 3D printer secara tepat dalam rangkaian studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi CNC dari 3D printer dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi CNC dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi CNC dan 3D printer, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (aplikasi CNC; 3D printer) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi CNC dan 3D printer pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi CNC dan 3D printer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi CNC dan 3D printer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi CNC dan 3D printer pada sistem nyata yang memuat aplikasi CNC: diketahui dan ditanyakan ditulis lebih dulu, pakem sensor Hall atau back-EMF membaca posisi rotor BLDC diterapkan pada aplikasi CNC dan 3D printer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi CNC diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi CNC dan 3D printer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi CNC dan 3D printer pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer" sebagai bekal masuk; tanpa bekal itu, aplikasi CNC dan 3D printer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi CNC dan 3D printer pada sistem nyata untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
