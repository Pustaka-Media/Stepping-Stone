<h1>Motor Servo: Closed-Loop Control</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Servo motor (DC/AC); encoder feedback; PID control; position/speed/torque mode; aplikasi robot dan automation; tuning. TIDAK membahas servo drive setup (dibahas di bidang 02 TEKNIK MESIN, rumpun Sensor dan Aktuator)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: motor Servo: Closed-Loop Control</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini; Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: motor Servo: Closed-Loop Control sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motor Servo: Closed-Loop Control. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: motor Servo: Closed-Loop Control.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: motor Servo: Closed-Loop Control</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: motor Servo: Closed-Loop Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: motor Servo: Closed-Loop Control yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem microstepping menghaluskan langkah sampai ±0,1 derajat diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: motor Servo: Closed-Loop Control dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: motor Servo: Closed-Loop Control. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sensor Hall atau back-EMF membaca posisi rotor BLDC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motor Servo: Closed-Loop Control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: motor Servo: Closed-Loop Control</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: motor Servo: Closed-Loop Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: motor Servo: Closed-Loop Control. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motor Servo: Closed-Loop Control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: motor Servo: Closed-Loop Control</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: motor Servo: Closed-Loop Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: motor Servo: Closed-Loop Control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motor Servo: Closed-Loop Control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: motor Servo: Closed-Loop Control</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: motor Servo: Closed-Loop Control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: microstepping menghaluskan langkah sampai ±0,1 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: motor Servo: Closed-Loop Control diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Servo: Closed-Loop Control. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: motor Servo: Closed-Loop Control dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: motor Servo: Closed-Loop Control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: motor Servo: Closed-Loop Control</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: motor Servo: Closed-Loop Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: motor Servo: Closed-Loop Control. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: motor Servo: Closed-Loop Control untuk dipakai pada bab berikutnya, "Keterkaitan PID control dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Keterkaitan PID control dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar PID control; Mekanisme PID control langkah demi langkah; Salah tafsir yang lazim mengenai PID control; Sejarah singkat pemahaman tentang PID control. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan PID control dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian keterkaitan PID control dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan PID control dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar PID control pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID control dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Pembaca dikenalkan pada kosakata pokoknya — PID control — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan PID control dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID control bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID control dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan PID control dengan bahasan lain di buku ini diambil kasus yang memuat PID control, lalu PID control dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID control dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID control harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan PID control dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme PID control langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PID control meletakkan bekal bagi seluruh rangkaian keterkaitan PID control dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme PID control langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan PID control dengan bahasan lain di buku ini dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PID control, kekeliruan khas pembaca adalah tertukar antara PID control dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme PID control langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian keterkaitan PID control dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PID control langkah demi langkah dalam keterkaitan PID control dengan bahasan lain di buku ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID control dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — BLDC berefisiensi 85-90% lewat komutasi elektronik. Unsur istilah yang menyusunnya (PID control) diurai lebih dulu, sebab kekeliruan pada keterkaitan PID control dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID control bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID control dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan PID control dengan bahasan lain di buku ini diambil kasus yang memuat PID control, lalu PID control dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID control dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID control harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan PID control dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PID control") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan PID control dengan bahasan lain di buku ini dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PID control, kekeliruan khas pembaca adalah tertukar antara PID control dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian keterkaitan PID control dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PID control dalam keterkaitan PID control dengan bahasan lain di buku ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID control dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — PID control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan PID control dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID control bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID control dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan PID control dengan bahasan lain di buku ini diambil kasus yang memuat PID control, lalu PID control dikerjakan mengikuti pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID control dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID control harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan PID control dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme PID control langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PID control langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan PID control dengan bahasan lain di buku ini dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PID control, kekeliruan khas pembaca adalah tertukar antara PID control dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian keterkaitan PID control dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID control dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PID control dalam keterkaitan PID control dengan bahasan lain di buku ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (PID control) diurai lebih dulu, sebab kekeliruan pada keterkaitan PID control dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan PID control dengan bahasan lain di buku ini yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan PID control dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PID control") dan subbab berikutnya ("Sintesis sementara mengenai PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian keterkaitan PID control dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PID control dalam keterkaitan PID control dengan bahasan lain di buku ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Unsur istilah yang menyusunnya (PID control) diurai lebih dulu, sebab kekeliruan pada keterkaitan PID control dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan PID control dengan bahasan lain di buku ini yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem microstepping menghaluskan langkah sampai ±0,1 derajat diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan PID control dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan PID control dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada servo motor (DC/AC)". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Parameter penentu dan sensitivitasnya pada servo motor (DC/AC)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui mekanisme servo motor (DC/AC) langkah demi langkah; Bukti, data, dan contoh pendukung servo motor (DC/AC); Penerapan servo motor (DC/AC) pada kasus nyata; Batas keabsahan dan kegagalan model servo motor (DC/AC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada servo motor (DC/AC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme servo motor (DC/AC) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan servo motor (DC/AC) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada servo motor (DC/AC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok servo motor (DC/AC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme servo motor (DC/AC) langkah demi langkah dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC)</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: servo motor (DC/AC) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (servo motor (DC/AC)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada servo motor (DC/AC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada servo motor (DC/AC) bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal servo motor (DC/AC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada servo motor (DC/AC) diambil kasus yang memuat servo motor (DC/AC), lalu servo motor (DC/AC) dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data servo motor (DC/AC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga servo motor (DC/AC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung servo motor (DC/AC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, servo motor (DC/AC) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada servo motor (DC/AC). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung servo motor (DC/AC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada servo motor (DC/AC) dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada servo motor (DC/AC), kekeliruan khas pembaca adalah tertukar antara servo motor (DC/AC) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung servo motor (DC/AC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan servo motor (DC/AC) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada servo motor (DC/AC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok servo motor (DC/AC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung servo motor (DC/AC) pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: servo motor (DC/AC) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (servo motor (DC/AC)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada servo motor (DC/AC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada servo motor (DC/AC) bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal servo motor (DC/AC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada servo motor (DC/AC) diambil kasus yang memuat servo motor (DC/AC), lalu servo motor (DC/AC) dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data servo motor (DC/AC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga servo motor (DC/AC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC). Ruang subbab sebelumnya ("Mekanisme servo motor (DC/AC) langkah demi langkah") dan subbab berikutnya ("Penerapan servo motor (DC/AC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme servo motor (DC/AC) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, servo motor (DC/AC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan servo motor (DC/AC) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada servo motor (DC/AC) dengan pakem torsi tahan stepper unggul di bawah 300 rpm; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan servo motor (DC/AC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan servo motor (DC/AC) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada servo motor (DC/AC). Pada akhir subbab, pembaca sanggup membedakan servo motor (DC/AC) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan servo motor (DC/AC) pada kasus nyata dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC)</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah servo motor (DC/AC), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — servo motor (DC/AC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada servo motor (DC/AC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks servo motor (DC/AC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada servo motor (DC/AC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada servo motor (DC/AC) yang memuat servo motor (DC/AC): diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada servo motor (DC/AC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada servo motor (DC/AC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada servo motor (DC/AC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung servo motor (DC/AC)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model servo motor (DC/AC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung servo motor (DC/AC)" sebagai bekal masuk; tanpa bekal itu, servo motor (DC/AC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model servo motor (DC/AC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada servo motor (DC/AC) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BLDC berefisiensi 85-90% lewat komutasi elektronik); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model servo motor (DC/AC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan servo motor (DC/AC) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada servo motor (DC/AC). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil servo motor (DC/AC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC)</li>
    <li>Pokok kegagalan model servo motor (DC/AC) pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah servo motor (DC/AC), dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (servo motor (DC/AC)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada servo motor (DC/AC) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks servo motor (DC/AC).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada servo motor (DC/AC), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada servo motor (DC/AC) yang memuat servo motor (DC/AC): diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada servo motor (DC/AC) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada servo motor (DC/AC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada servo motor (DC/AC), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC). Ruang subbab sebelumnya ("Penerapan servo motor (DC/AC) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait servo motor (DC/AC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan servo motor (DC/AC) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, servo motor (DC/AC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait servo motor (DC/AC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem microstepping menghaluskan langkah sampai ±0,1 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait servo motor (DC/AC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan servo motor (DC/AC) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada servo motor (DC/AC). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok servo motor (DC/AC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait servo motor (DC/AC) dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC)</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: servo motor (DC/AC) dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — servo motor (DC/AC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada servo motor (DC/AC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada servo motor (DC/AC) bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal servo motor (DC/AC) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada servo motor (DC/AC) diambil kasus yang memuat servo motor (DC/AC), lalu servo motor (DC/AC) dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data servo motor (DC/AC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga servo motor (DC/AC) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model servo motor (DC/AC)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang servo motor (DC/AC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model servo motor (DC/AC)" sebagai bekal masuk; tanpa bekal itu, servo motor (DC/AC) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang servo motor (DC/AC)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada servo motor (DC/AC) dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang servo motor (DC/AC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan servo motor (DC/AC) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada servo motor (DC/AC). Pada akhir subbab, pembaca sanggup membedakan servo motor (DC/AC) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang servo motor (DC/AC) dalam parameter penentu dan sensitivitasnya pada servo motor (DC/AC)</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti servo motor (DC/AC) sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — servo motor (DC/AC) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada servo motor (DC/AC), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur servo motor (DC/AC) diringkas oleh pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi servo motor (DC/AC) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus servo motor (DC/AC) dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada servo motor (DC/AC), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data servo motor (DC/AC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang servo motor (DC/AC) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada servo motor (DC/AC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait servo motor (DC/AC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait servo motor (DC/AC)" sebagai bekal masuk; tanpa bekal itu, servo motor (DC/AC) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada servo motor (DC/AC) untuk dipakai pada bab berikutnya, "Keterkaitan encoder feedback dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem torsi tahan stepper unggul di bawah 300 rpm; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil servo motor (DC/AC) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Keterkaitan encoder feedback dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian encoder feedback dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar encoder feedback; Mekanisme encoder feedback langkah demi langkah; Bukti, data, dan contoh pendukung encoder feedback. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan encoder feedback dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian encoder feedback dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian keterkaitan encoder feedback dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian encoder feedback dalam keterkaitan encoder feedback dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan encoder feedback dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan encoder feedback dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, encoder feedback meletakkan bekal bagi seluruh rangkaian keterkaitan encoder feedback dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian keterkaitan encoder feedback dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan encoder feedback dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar encoder feedback pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan encoder feedback dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan encoder feedback dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian encoder feedback dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme encoder feedback langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian encoder feedback dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme encoder feedback langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada encoder feedback rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan encoder feedback dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme encoder feedback langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian keterkaitan encoder feedback dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan encoder feedback dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme encoder feedback langkah demi langkah dalam keterkaitan encoder feedback dengan bahasan lain di buku ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan encoder feedback dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan encoder feedback dengan bahasan lain di buku ini diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan encoder feedback dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar encoder feedback") dan subbab berikutnya ("Bukti, data, dan contoh pendukung encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan encoder feedback dengan bahasan lain di buku ini dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada encoder feedback, kekeliruan khas pembaca adalah tertukar antara encoder feedback dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian keterkaitan encoder feedback dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan encoder feedback dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung encoder feedback pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada keterkaitan encoder feedback dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan encoder feedback dengan bahasan lain di buku ini yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem microstepping menghaluskan langkah sampai ±0,1 derajat diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan encoder feedback dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme encoder feedback langkah demi langkah") dan subbab berikutnya ("Penerapan encoder feedback pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme encoder feedback langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan encoder feedback pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem torsi tahan stepper unggul di bawah 300 rpm dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan encoder feedback pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian keterkaitan encoder feedback dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan encoder feedback dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan encoder feedback pada kasus nyata dalam keterkaitan encoder feedback dengan bahasan lain di buku ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan encoder feedback dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan encoder feedback dengan bahasan lain di buku ini diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan encoder feedback dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung encoder feedback") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan encoder feedback dengan bahasan lain di buku ini dengan pakem torsi tahan stepper unggul di bawah 300 rpm; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada encoder feedback, kekeliruan khas pembaca adalah tertukar antara encoder feedback dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian keterkaitan encoder feedback dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan encoder feedback dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan encoder feedback dalam keterkaitan encoder feedback dengan bahasan lain di buku ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan encoder feedback dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan encoder feedback dengan bahasan lain di buku ini diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem sensor Hall atau back-EMF membaca posisi rotor BLDC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan encoder feedback dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan encoder feedback pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan encoder feedback pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan encoder feedback dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Studi kasus: encoder feedback pada sistem nyata". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan keterkaitan encoder feedback dengan bahasan lain di buku ini dengan pakem microstepping menghaluskan langkah sampai ±0,1 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada encoder feedback, kekeliruan khas pembaca adalah tertukar antara encoder feedback dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Studi kasus: encoder feedback pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian encoder feedback dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung encoder feedback; Penerapan encoder feedback pada kasus nyata; Salah tafsir yang lazim mengenai encoder feedback. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: encoder feedback pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian encoder feedback dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian studi kasus: encoder feedback pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian encoder feedback dalam studi kasus: encoder feedback pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: encoder feedback pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: encoder feedback pada sistem nyata yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: encoder feedback pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, encoder feedback meletakkan bekal bagi seluruh rangkaian studi kasus: encoder feedback pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian studi kasus: encoder feedback pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: encoder feedback pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung encoder feedback pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: encoder feedback pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: encoder feedback pada sistem nyata yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: encoder feedback pada sistem nyata. Ruang subbab sebelumnya ("Pengertian encoder feedback dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan encoder feedback pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian encoder feedback dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan encoder feedback pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan encoder feedback pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian studi kasus: encoder feedback pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: encoder feedback pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan encoder feedback pada kasus nyata dalam studi kasus: encoder feedback pada sistem nyata</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: encoder feedback pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: encoder feedback pada sistem nyata diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: encoder feedback pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung encoder feedback") dan subbab berikutnya ("Salah tafsir yang lazim mengenai encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan studi kasus: encoder feedback pada sistem nyata dengan pakem microstepping menghaluskan langkah sampai ±0,1 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada encoder feedback, kekeliruan khas pembaca adalah tertukar antara encoder feedback dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian studi kasus: encoder feedback pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai encoder feedback dalam studi kasus: encoder feedback pada sistem nyata</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada studi kasus: encoder feedback pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem torsi tahan stepper unggul di bawah 300 rpm pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: encoder feedback pada sistem nyata. Ruang subbab sebelumnya ("Penerapan encoder feedback pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan encoder feedback pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada encoder feedback rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: encoder feedback pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian studi kasus: encoder feedback pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: encoder feedback pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan encoder feedback dalam studi kasus: encoder feedback pada sistem nyata</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada studi kasus: encoder feedback pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: encoder feedback pada sistem nyata yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: encoder feedback pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai encoder feedback") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem microstepping menghaluskan langkah sampai ±0,1 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada encoder feedback ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (stepper standar 1,8 derajat per langkah; 0,9 setengah langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian studi kasus: encoder feedback pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam encoder feedback dalam studi kasus: encoder feedback pada sistem nyata</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: encoder feedback pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: encoder feedback pada sistem nyata diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: encoder feedback pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan encoder feedback") dan subbab berikutnya ("Sintesis sementara mengenai encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan studi kasus: encoder feedback pada sistem nyata dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian studi kasus: encoder feedback pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: encoder feedback pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai encoder feedback dalam studi kasus: encoder feedback pada sistem nyata</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada studi kasus: encoder feedback pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: encoder feedback pada sistem nyata. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: encoder feedback pada sistem nyata untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang position/speed/torque mode". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Sejarah perkembangan pemahaman tentang position/speed/torque mode</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian position/speed/torque mode dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar position/speed/torque mode; Mekanisme position/speed/torque mode langkah demi langkah; Penerapan position/speed/torque mode pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang position/speed/torque mode sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian position/speed/torque mode dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang position/speed/torque mode. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai position/speed/torque mode — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian position/speed/torque mode dalam sejarah perkembangan pemahaman tentang position/speed/torque mode</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: position/speed/torque mode dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — torsi tahan stepper unggul di bawah 300 rpm. Pembaca dikenalkan pada kosakata pokoknya — position/speed/torque mode — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang position/speed/torque mode, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada position/speed/torque mode bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal position/speed/torque mode dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang position/speed/torque mode diambil kasus yang memuat position/speed/torque mode, lalu position/speed/torque mode dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data position/speed/torque mode dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga position/speed/torque mode harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang position/speed/torque mode. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar position/speed/torque mode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, position/speed/torque mode meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang position/speed/torque mode. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar position/speed/torque mode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang position/speed/torque mode dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar position/speed/torque mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang position/speed/torque mode. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil position/speed/torque mode dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang position/speed/torque mode</li>
    <li>Pokok hubungan dasar position/speed/torque mode pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah position/speed/torque mode, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Unsur istilah yang menyusunnya (position/speed/torque mode) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang position/speed/torque mode umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks position/speed/torque mode.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada position/speed/torque mode, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang position/speed/torque mode yang memuat position/speed/torque mode: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada position/speed/torque mode baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada position/speed/torque mode diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada position/speed/torque mode, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang position/speed/torque mode dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian position/speed/torque mode dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme position/speed/torque mode langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian position/speed/torque mode dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, position/speed/torque mode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme position/speed/torque mode langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem microstepping menghaluskan langkah sampai ±0,1 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada position/speed/torque mode ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (stepper standar 1,8 derajat per langkah; 0,9 setengah langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme position/speed/torque mode langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang position/speed/torque mode. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai position/speed/torque mode — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme position/speed/torque mode langkah demi langkah dalam sejarah perkembangan pemahaman tentang position/speed/torque mode</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti position/speed/torque mode sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Pembaca dikenalkan pada kosakata pokoknya — position/speed/torque mode — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang position/speed/torque mode, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur position/speed/torque mode diringkas oleh pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi position/speed/torque mode pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus position/speed/torque mode dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada position/speed/torque mode, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data position/speed/torque mode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang position/speed/torque mode dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang position/speed/torque mode. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar position/speed/torque mode") dan subbab berikutnya ("Penerapan position/speed/torque mode pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar position/speed/torque mode" sebagai bekal masuk; tanpa bekal itu, position/speed/torque mode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan position/speed/torque mode pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil position/speed/torque mode sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada position/speed/torque mode rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang position/speed/torque mode. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan position/speed/torque mode pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang position/speed/torque mode. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai position/speed/torque mode — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan position/speed/torque mode pada kasus nyata dalam sejarah perkembangan pemahaman tentang position/speed/torque mode</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: position/speed/torque mode dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — sensor Hall atau back-EMF membaca posisi rotor BLDC. Istilah penyusunnya — position/speed/torque mode — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang position/speed/torque mode. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada position/speed/torque mode bertumpu pada pakem kelompok ini: microstepping menghaluskan langkah sampai ±0,1 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal position/speed/torque mode dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang position/speed/torque mode diambil kasus yang memuat position/speed/torque mode, lalu position/speed/torque mode dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data position/speed/torque mode dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga position/speed/torque mode harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang position/speed/torque mode. Ruang subbab sebelumnya ("Mekanisme position/speed/torque mode langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model position/speed/torque mode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme position/speed/torque mode langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, position/speed/torque mode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model position/speed/torque mode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang position/speed/torque mode dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada position/speed/torque mode, kekeliruan khas pembaca adalah tertukar antara position/speed/torque mode dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model position/speed/torque mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang position/speed/torque mode. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok position/speed/torque mode tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang position/speed/torque mode</li>
    <li>Pokok kegagalan model position/speed/torque mode pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah position/speed/torque mode, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — position/speed/torque mode — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang position/speed/torque mode, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks position/speed/torque mode.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada position/speed/torque mode, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang position/speed/torque mode yang memuat position/speed/torque mode: diketahui dan ditanyakan ditulis lebih dulu, pakem microstepping menghaluskan langkah sampai ±0,1 derajat diterapkan pada position/speed/torque mode baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada position/speed/torque mode diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada position/speed/torque mode, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang position/speed/torque mode. Ruang subbab sebelumnya ("Penerapan position/speed/torque mode pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai position/speed/torque mode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan position/speed/torque mode pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, position/speed/torque mode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai position/speed/torque mode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai position/speed/torque mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang position/speed/torque mode. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok position/speed/torque mode tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai position/speed/torque mode dalam sejarah perkembangan pemahaman tentang position/speed/torque mode</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti position/speed/torque mode sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Pembaca dikenalkan pada kosakata pokoknya — position/speed/torque mode — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang position/speed/torque mode, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur position/speed/torque mode diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi position/speed/torque mode pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus position/speed/torque mode dari awal sampai akhir: rumusan soal, penerapan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik pada position/speed/torque mode, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data position/speed/torque mode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang position/speed/torque mode dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang position/speed/torque mode. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model position/speed/torque mode") dan subbab berikutnya ("Sintesis sementara mengenai position/speed/torque mode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model position/speed/torque mode" sebagai bekal masuk; tanpa bekal itu, position/speed/torque mode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai position/speed/torque mode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil position/speed/torque mode sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada position/speed/torque mode rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang position/speed/torque mode. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai position/speed/torque mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang position/speed/torque mode. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil position/speed/torque mode dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai position/speed/torque mode dalam sejarah perkembangan pemahaman tentang position/speed/torque mode</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: position/speed/torque mode dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — BLDC berefisiensi 85-90% lewat komutasi elektronik. Unsur istilah yang menyusunnya (position/speed/torque mode) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang position/speed/torque mode umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada position/speed/torque mode bertumpu pada pakem kelompok ini: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal position/speed/torque mode dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang position/speed/torque mode diambil kasus yang memuat position/speed/torque mode, lalu position/speed/torque mode dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data position/speed/torque mode dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga position/speed/torque mode harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang position/speed/torque mode dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai position/speed/torque mode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai position/speed/torque mode" sebagai bekal masuk; tanpa bekal itu, position/speed/torque mode kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang position/speed/torque mode untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang aplikasi robot dan automation". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang position/speed/torque mode dengan pakem microstepping menghaluskan langkah sampai ±0,1 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Salah tafsir yang lazim tentang aplikasi robot dan automation</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian aplikasi robot dan automation dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi robot dan automation; Bukti, data, dan contoh pendukung aplikasi robot dan automation; Salah tafsir yang lazim mengenai aplikasi robot dan automation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi robot dan automation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi robot dan automation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi robot dan automation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi robot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi robot dalam salah tafsir yang lazim tentang aplikasi robot dan automation</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi robot dan automation dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Istilah penyusunnya — aplikasi robot; automation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi robot dan automation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi robot dan automation bertumpu pada pakem kelompok ini: servo berumpan balik encoder dengan kendali PID. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi robot dan automation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi robot dan automation diambil kasus yang memuat aplikasi robot, lalu aplikasi robot dan automation dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi robot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi robot dan automation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi robot dan automation. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi robot dan automation meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang aplikasi robot dan automation. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi robot dan automation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi robot dan automation dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi robot dan automation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi robot dan automation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi robot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang aplikasi robot dan automation</li>
    <li>Pokok hubungan dasar aplikasi robot pada subbab ini</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi robot dan automation, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Pembaca dikenalkan pada kosakata pokoknya — aplikasi robot; automation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi robot dan automation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi robot dan automation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi robot dan automation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi robot dan automation yang memuat aplikasi robot: diketahui dan ditanyakan ditulis lebih dulu, pakem sensor Hall atau back-EMF membaca posisi rotor BLDC diterapkan pada aplikasi robot dan automation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi robot dan automation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi robot dan automation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi robot dan automation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi robot dan automation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi robot dan automation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi robot dan automation ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (servo berumpan balik encoder dengan kendali PID); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi robot dan automation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi robot dan automation. Pada akhir subbab, pembaca sanggup membedakan aplikasi robot dari automation dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi robot dan automation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang aplikasi robot dan automation</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi robot pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi robot dan automation, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Istilah penyusunnya — aplikasi robot; automation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi robot dan automation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi robot dan automation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi robot dan automation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi robot dan automation yang memuat aplikasi robot: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada aplikasi robot dan automation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi robot dan automation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi robot dan automation. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi robot dan automation") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi robot dan automation" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi robot dan automation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem servo berumpan balik encoder dengan kendali PID dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi robot dan automation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi robot dan automation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi robot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi robot dalam salah tafsir yang lazim tentang aplikasi robot dan automation</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi robot dan automation sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Istilah penyusunnya — aplikasi robot; automation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi robot dan automation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi robot dan automation diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi robot dan automation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi robot dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada aplikasi robot dan automation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi robot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi robot dan automation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi robot dan automation. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi robot dan automation") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi robot dan automation" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi robot dan automation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi robot dan automation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi robot dan automation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang aplikasi robot dan automation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi robot dan automation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi robot dan automation. Pada akhir subbab, pembaca sanggup membedakan aplikasi robot dari automation dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi robot dan automation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi robot dalam salah tafsir yang lazim tentang aplikasi robot dan automation</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi robot dan automation, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — aplikasi robot; automation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi robot dan automation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi robot dan automation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi robot dan automation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi robot dan automation yang memuat aplikasi robot: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada aplikasi robot dan automation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi robot dan automation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi robot dan automation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi robot dan automation" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang aplikasi robot dan automation untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami tuning". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perbandingan pendekatan dalam memahami tuning</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian tuning dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar tuning; Penerapan tuning pada kasus nyata; Pertanyaan terbuka terkait tuning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami tuning sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian tuning dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning. Pada akhir subbab, pembaca sanggup membedakan tuning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami tuning.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian tuning dalam perbandingan pendekatan dalam memahami tuning</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (tuning) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami tuning. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tuning meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami tuning. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem servo berumpan balik encoder dengan kendali PID; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami tuning</li>
    <li>Pokok hubungan dasar tuning pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning bertumpu pada pakem kelompok ini: servo berumpan balik encoder dengan kendali PID. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami tuning diambil kasus yang memuat tuning, lalu tuning dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami tuning. Ruang subbab sebelumnya ("Pengertian tuning dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan tuning pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian tuning dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan tuning pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami tuning dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tuning, kekeliruan khas pembaca adalah tertukar antara tuning dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan tuning pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan tuning pada kasus nyata dalam perbandingan pendekatan dalam memahami tuning</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Unsur istilah yang menyusunnya (tuning) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning diringkas oleh pakem kelompok berikut: servo berumpan balik encoder dengan kendali PID. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning dari awal sampai akhir: rumusan soal, penerapan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik pada tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami tuning. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar tuning") dan subbab berikutnya ("Pertanyaan terbuka terkait tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar tuning" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tuning rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami tuning. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem servo berumpan balik encoder dengan kendali PID, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait tuning dalam perbandingan pendekatan dalam memahami tuning</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Unsur istilah yang menyusunnya (tuning) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan balik encoder dengan kendali PID pada tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami tuning. Ruang subbab sebelumnya ("Penerapan tuning pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan tuning pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang tuning dalam perbandingan pendekatan dalam memahami tuning</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Istilah penyusunnya — tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning diringkas oleh pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan balik encoder dengan kendali PID pada tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami tuning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait tuning") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait tuning" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem torsi tahan stepper unggul di bawah 300 rpm; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam tuning dalam perbandingan pendekatan dalam memahami tuning</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Pembaca dikenalkan pada kosakata pokoknya — tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan balik encoder dengan kendali PID pada tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami tuning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang tuning") dan subbab berikutnya ("Sintesis sementara mengenai tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang tuning" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai tuning dalam perbandingan pendekatan dalam memahami tuning</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami tuning diambil kasus yang memuat tuning, lalu tuning dikerjakan mengikuti pakem servo berumpan balik encoder dengan kendali PID sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami tuning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam tuning" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami tuning untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami PID control". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami tuning dengan pakem torsi tahan stepper unggul di bawah 300 rpm; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Perbandingan pendekatan dalam memahami PID control</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian PID control dan kedudukannya dalam bab ini; Mekanisme PID control langkah demi langkah; Bukti, data, dan contoh pendukung PID control; Salah tafsir yang lazim mengenai PID control. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami PID control sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PID control dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PID control dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID control sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (PID control) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami PID control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID control diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID control pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID control dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada PID control, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID control yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID control dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme PID control langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PID control meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami PID control. Ke depan, hasilnya diteruskan ke "Mekanisme PID control langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID control sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme PID control langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID control dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PID control langkah demi langkah dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Unsur istilah yang menyusunnya (PID control) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami PID control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PID control yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian PID control dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PID control dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PID control ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (torsi tahan stepper unggul di bawah 300 rpm); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID control dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PID control pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Istilah penyusunnya — PID control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PID control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PID control yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PID control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme PID control langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PID control langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem torsi tahan stepper unggul di bawah 300 rpm dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PID control dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID control sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Unsur istilah yang menyusunnya (PID control) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami PID control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID control diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID control pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID control dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada PID control, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID control yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID control dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PID control. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PID control") dan subbab berikutnya ("Pertanyaan terbuka terkait PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID control sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PID control rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami PID control. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PID control dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Unsur istilah yang menyusunnya (PID control) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami PID control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PID control yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PID control. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PID control") dan subbab berikutnya ("Sintesis sementara mengenai PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PID control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai PID control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID control secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PID control dalam perbandingan pendekatan dalam memahami PID control</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID control, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Istilah penyusunnya — PID control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PID control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PID control yang memuat PID control: diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada PID control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PID control. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PID control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PID control" sebagai bekal masuk; tanpa bekal itu, PID control kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami PID control untuk dipakai pada bab berikutnya, "Studi kasus: position/speed/torque mode pada sistem nyata". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem servo berumpan balik encoder dengan kendali PID dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Studi kasus: position/speed/torque mode pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian position/speed/torque mode dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar position/speed/torque mode; Sejarah singkat pemahaman tentang position/speed/torque mode; Teknik pengukuran yang terkait dengan position/speed/torque mode. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: position/speed/torque mode pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian position/speed/torque mode dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian studi kasus: position/speed/torque mode pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai position/speed/torque mode — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian position/speed/torque mode dalam studi kasus: position/speed/torque mode pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti position/speed/torque mode sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — position/speed/torque mode — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: position/speed/torque mode pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur position/speed/torque mode diringkas oleh pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi position/speed/torque mode pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus position/speed/torque mode dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan balik encoder dengan kendali PID pada position/speed/torque mode, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data position/speed/torque mode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang position/speed/torque mode dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: position/speed/torque mode pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar position/speed/torque mode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, position/speed/torque mode meletakkan bekal bagi seluruh rangkaian studi kasus: position/speed/torque mode pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar position/speed/torque mode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil position/speed/torque mode sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar position/speed/torque mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian studi kasus: position/speed/torque mode pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok position/speed/torque mode tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: position/speed/torque mode pada sistem nyata</li>
    <li>Pokok hubungan dasar position/speed/torque mode pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti position/speed/torque mode sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Unsur istilah yang menyusunnya (position/speed/torque mode) diurai lebih dulu, sebab kekeliruan pada studi kasus: position/speed/torque mode pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur position/speed/torque mode diringkas oleh pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi position/speed/torque mode pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus position/speed/torque mode dari awal sampai akhir: rumusan soal, penerapan pakem torsi tahan stepper unggul di bawah 300 rpm pada position/speed/torque mode, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data position/speed/torque mode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang position/speed/torque mode dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: position/speed/torque mode pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian position/speed/torque mode dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang position/speed/torque mode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian position/speed/torque mode dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, position/speed/torque mode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang position/speed/torque mode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil position/speed/torque mode sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada position/speed/torque mode rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: position/speed/torque mode pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem microstepping menghaluskan langkah sampai ±0,1 derajat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang position/speed/torque mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian studi kasus: position/speed/torque mode pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai position/speed/torque mode — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang position/speed/torque mode dalam studi kasus: position/speed/torque mode pada sistem nyata</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: position/speed/torque mode dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Pembaca dikenalkan pada kosakata pokoknya — position/speed/torque mode — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: position/speed/torque mode pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada position/speed/torque mode bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal position/speed/torque mode dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: position/speed/torque mode pada sistem nyata diambil kasus yang memuat position/speed/torque mode, lalu position/speed/torque mode dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data position/speed/torque mode dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga position/speed/torque mode harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: position/speed/torque mode pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar position/speed/torque mode") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan position/speed/torque mode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar position/speed/torque mode" sebagai bekal masuk; tanpa bekal itu, position/speed/torque mode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan position/speed/torque mode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan studi kasus: position/speed/torque mode pada sistem nyata dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan position/speed/torque mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian studi kasus: position/speed/torque mode pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok position/speed/torque mode tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan position/speed/torque mode dalam studi kasus: position/speed/torque mode pada sistem nyata</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti position/speed/torque mode sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — position/speed/torque mode — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: position/speed/torque mode pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur position/speed/torque mode diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi position/speed/torque mode pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus position/speed/torque mode dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan balik encoder dengan kendali PID pada position/speed/torque mode, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data position/speed/torque mode yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang position/speed/torque mode dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: position/speed/torque mode pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang position/speed/torque mode") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam position/speed/torque mode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang position/speed/torque mode" sebagai bekal masuk; tanpa bekal itu, position/speed/torque mode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam position/speed/torque mode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil position/speed/torque mode sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada position/speed/torque mode rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: position/speed/torque mode pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam position/speed/torque mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian studi kasus: position/speed/torque mode pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok position/speed/torque mode tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam position/speed/torque mode dalam studi kasus: position/speed/torque mode pada sistem nyata</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah position/speed/torque mode, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Istilah penyusunnya — position/speed/torque mode — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: position/speed/torque mode pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks position/speed/torque mode.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada position/speed/torque mode, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: position/speed/torque mode pada sistem nyata yang memuat position/speed/torque mode: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada position/speed/torque mode baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada position/speed/torque mode diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada position/speed/torque mode, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: position/speed/torque mode pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan position/speed/torque mode") dan subbab berikutnya ("Sintesis sementara mengenai position/speed/torque mode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan position/speed/torque mode" sebagai bekal masuk; tanpa bekal itu, position/speed/torque mode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai position/speed/torque mode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai position/speed/torque mode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan position/speed/torque mode secara tepat dalam rangkaian studi kasus: position/speed/torque mode pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan position/speed/torque mode dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: position/speed/torque mode pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai position/speed/torque mode dalam studi kasus: position/speed/torque mode pada sistem nyata</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: position/speed/torque mode dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — microstepping menghaluskan langkah sampai ±0,1 derajat. Istilah penyusunnya — position/speed/torque mode — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: position/speed/torque mode pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada position/speed/torque mode bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal position/speed/torque mode dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: position/speed/torque mode pada sistem nyata diambil kasus yang memuat position/speed/torque mode, lalu position/speed/torque mode dikerjakan mengikuti pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data position/speed/torque mode dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga position/speed/torque mode harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: position/speed/torque mode pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam position/speed/torque mode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam position/speed/torque mode" sebagai bekal masuk; tanpa bekal itu, position/speed/torque mode kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: position/speed/torque mode pada sistem nyata untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada encoder feedback". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan studi kasus: position/speed/torque mode pada sistem nyata dengan pakem servo berumpan balik encoder dengan kendali PID; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Parameter penentu dan sensitivitasnya pada encoder feedback</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian encoder feedback dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar encoder feedback; Pertanyaan terbuka terkait encoder feedback; Sejarah singkat pemahaman tentang encoder feedback. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada encoder feedback sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian encoder feedback dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok encoder feedback tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian encoder feedback dalam parameter penentu dan sensitivitasnya pada encoder feedback</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada encoder feedback. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, encoder feedback meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok encoder feedback tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada encoder feedback</li>
    <li>Pokok hubungan dasar encoder feedback pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada encoder feedback. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada encoder feedback yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem BLDC berefisiensi 85-90% lewat komutasi elektronik diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian encoder feedback dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian encoder feedback dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem microstepping menghaluskan langkah sampai ±0,1 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada encoder feedback ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (stepper standar 1,8 derajat per langkah; 0,9 setengah langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait encoder feedback dalam parameter penentu dan sensitivitasnya pada encoder feedback</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada encoder feedback. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar encoder feedback") dan subbab berikutnya ("Sejarah singkat pemahaman tentang encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada encoder feedback.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang encoder feedback dalam parameter penentu dan sensitivitasnya pada encoder feedback</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem torsi tahan stepper unggul di bawah 300 rpm pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada encoder feedback. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait encoder feedback") dan subbab berikutnya ("Sintesis sementara mengenai encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada encoder feedback. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai encoder feedback dalam parameter penentu dan sensitivitasnya pada encoder feedback</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada encoder feedback yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada encoder feedback untuk dipakai pada bab berikutnya, "Mekanisme di balik aplikasi robot dan automation". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Mekanisme di balik aplikasi robot dan automation</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi robot dan automation; Penerapan aplikasi robot dan automation pada kasus nyata; Pertanyaan terbuka terkait aplikasi robot dan automation; Teknik pengukuran yang terkait dengan aplikasi robot dan automation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aplikasi robot dan automation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi robot dan automation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian mekanisme di balik aplikasi robot dan automation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi robot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik aplikasi robot dan automation</li>
    <li>Pokok hubungan dasar aplikasi robot pada subbab ini</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi robot dan automation sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (aplikasi robot; automation) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi robot dan automation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi robot dan automation diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi robot dan automation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi robot dari awal sampai akhir: rumusan soal, penerapan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah pada aplikasi robot dan automation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi robot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi robot dan automation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi robot dan automation. Ruang subbab berikutnya ("Penerapan aplikasi robot dan automation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi robot dan automation meletakkan bekal bagi seluruh rangkaian mekanisme di balik aplikasi robot dan automation. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi robot dan automation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi robot dan automation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi robot dan automation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik aplikasi robot dan automation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi robot dan automation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian mekanisme di balik aplikasi robot dan automation. Pada akhir subbab, pembaca sanggup membedakan aplikasi robot dari automation dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi robot dan automation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi robot dalam mekanisme di balik aplikasi robot dan automation</li>
    <li>Pokok automation pada kasus nyata pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi robot dan automation dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — aplikasi robot; automation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi robot dan automation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi robot dan automation bertumpu pada pakem kelompok ini: microstepping menghaluskan langkah sampai ±0,1 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi robot dan automation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi robot dan automation diambil kasus yang memuat aplikasi robot, lalu aplikasi robot dan automation dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi robot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi robot dan automation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi robot dan automation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi robot dan automation") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi robot dan automation" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi robot dan automation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi robot dan automation dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi robot dan automation, kekeliruan khas pembaca adalah tertukar antara aplikasi robot dan automation, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi robot dan automation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian mekanisme di balik aplikasi robot dan automation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi robot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi robot dalam mekanisme di balik aplikasi robot dan automation</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi robot dan automation dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (aplikasi robot; automation) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi robot dan automation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi robot dan automation bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi robot dan automation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi robot dan automation diambil kasus yang memuat aplikasi robot, lalu aplikasi robot dan automation dikerjakan mengikuti pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi robot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi robot dan automation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi robot dan automation. Ruang subbab sebelumnya ("Penerapan aplikasi robot dan automation pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi robot dan automation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi robot dan automation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi robot dan automation dengan pakem microstepping menghaluskan langkah sampai ±0,1 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi robot dan automation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian mekanisme di balik aplikasi robot dan automation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi robot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi robot dalam mekanisme di balik aplikasi robot dan automation</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi robot dan automation dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (aplikasi robot; automation) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi robot dan automation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi robot dan automation bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi robot dan automation dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi robot dan automation diambil kasus yang memuat aplikasi robot, lalu aplikasi robot dan automation dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi robot dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi robot dan automation harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi robot dan automation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi robot dan automation") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi robot dan automation" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi robot dan automation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi robot dan automation dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi robot dan automation, kekeliruan khas pembaca adalah tertukar antara aplikasi robot dan automation, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi robot dan automation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian mekanisme di balik aplikasi robot dan automation. Pada akhir subbab, pembaca sanggup membedakan aplikasi robot dari automation dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi robot dan automation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi robot dalam mekanisme di balik aplikasi robot dan automation</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi robot dan automation sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — aplikasi robot; automation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi robot dan automation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi robot dan automation diringkas oleh pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi robot dan automation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi robot dari awal sampai akhir: rumusan soal, penerapan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah pada aplikasi robot dan automation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi robot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi robot dan automation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi robot dan automation. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi robot dan automation" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aplikasi robot dan automation untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi robot dan automation". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi robot dan automation sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Parameter penentu dan sensitivitasnya pada aplikasi robot dan automation</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian aplikasi robot dan automation dan kedudukannya dalam bab ini; Penerapan aplikasi robot dan automation pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi robot dan automation; Salah tafsir yang lazim mengenai aplikasi robot dan automation. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi robot dan automation sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi robot dan automation dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi robot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi robot dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi robot dan automation, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Unsur istilah yang menyusunnya (aplikasi robot; automation) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi robot dan automation umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi robot dan automation.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi robot dan automation, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi robot dan automation yang memuat aplikasi robot: diketahui dan ditanyakan ditulis lebih dulu, pakem microstepping menghaluskan langkah sampai ±0,1 derajat diterapkan pada aplikasi robot dan automation baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi robot diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi robot dan automation, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi robot dan automation dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi robot dan automation pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi robot dan automation meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi robot dan automation pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem servo berumpan balik encoder dengan kendali PID dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi robot dan automation pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi robot dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi robot dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation</li>
    <li>Pokok automation pada kasus nyata pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi robot dan automation sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Istilah penyusunnya — aplikasi robot; automation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi robot dan automation diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi robot dan automation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi robot dari awal sampai akhir: rumusan soal, penerapan pakem torsi tahan stepper unggul di bawah 300 rpm pada aplikasi robot dan automation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi robot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi robot dan automation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi robot dan automation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi robot dan automation dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi robot dan automation dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi robot dan automation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi robot dan automation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi robot dan automation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi robot dan automation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi robot tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation</li>
    <li>Pokok kegagalan model aplikasi robot pada subbab ini</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi robot dan automation sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Istilah penyusunnya — aplikasi robot; automation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi robot dan automation diringkas oleh pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi robot dan automation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi robot dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada aplikasi robot dan automation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi robot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi robot dan automation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Ruang subbab sebelumnya ("Penerapan aplikasi robot dan automation pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi robot dan automation pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi robot dan automation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem servo berumpan balik encoder dengan kendali PID; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi robot dan automation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi robot dan automation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Pada akhir subbab, pembaca sanggup membedakan aplikasi robot dari automation dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi robot dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi robot dan automation sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — aplikasi robot; automation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi robot dan automation diringkas oleh pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi robot dan automation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi robot dari awal sampai akhir: rumusan soal, penerapan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik pada aplikasi robot dan automation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi robot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi robot dan automation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi robot dan automation") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi robot dan automation" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi robot dan automation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi robot dan automation sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi robot dan automation rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem microstepping menghaluskan langkah sampai ±0,1 derajat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi robot dan automation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi robot — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi robot dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi robot dan automation sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Pembaca dikenalkan pada kosakata pokoknya — aplikasi robot; automation — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi robot dan automation, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi robot dan automation diringkas oleh pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi robot dan automation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi robot dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada aplikasi robot dan automation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi robot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi robot dan automation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi robot dan automation") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi robot dan automation" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi robot dan automation", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem servo berumpan balik encoder dengan kendali PID; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi robot dan automation sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi robot dan automation</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi robot dan automation secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Pada akhir subbab, pembaca sanggup membedakan aplikasi robot dari automation dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi robot dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation</li>
    <li>Pokok automation pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi robot dan automation sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Istilah penyusunnya — aplikasi robot; automation — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi robot dan automation. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi robot dan automation diringkas oleh pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi robot dan automation pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi robot dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada aplikasi robot dan automation, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi robot yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi robot dan automation dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi robot dan automation dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi robot dan automation") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi robot dan automation" sebagai bekal masuk; tanpa bekal itu, aplikasi robot dan automation kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi robot dan automation untuk dipakai pada bab berikutnya, "Tuning". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi robot dan automation sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Tuning</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian tuning dan kedudukannya dalam bab ini; Mekanisme tuning langkah demi langkah; Pertanyaan terbuka terkait tuning; Teknik pengukuran yang terkait dengan tuning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tuning sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian tuning dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian tuning dalam tuning</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tuning yang memuat tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tuning. Ruang subbab berikutnya ("Mekanisme tuning langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tuning meletakkan bekal bagi seluruh rangkaian tuning. Ke depan, hasilnya diteruskan ke "Mekanisme tuning langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme tuning langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian tuning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tuning langkah demi langkah dalam tuning</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Pembaca dikenalkan pada kosakata pokoknya — tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tuning yang memuat tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem sensor Hall atau back-EMF membaca posisi rotor BLDC diterapkan pada tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tuning. Ruang subbab sebelumnya ("Pengertian tuning dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian tuning dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tuning ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (microstepping menghaluskan langkah sampai ±0,1 derajat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait tuning dalam tuning</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Pembaca dikenalkan pada kosakata pokoknya — tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tuning yang memuat tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem servo berumpan balik encoder dengan kendali PID diterapkan pada tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tuning. Ruang subbab sebelumnya ("Mekanisme tuning langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tuning langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan tuning dalam tuning</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Pembaca dikenalkan pada kosakata pokoknya — tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning diringkas oleh pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning dari awal sampai akhir: rumusan soal, penerapan pakem servo berumpan balik encoder dengan kendali PID pada tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tuning. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait tuning") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait tuning" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tuning rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam tuning. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian tuning. Pada akhir subbab, pembaca sanggup membedakan tuning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam tuning.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam tuning dalam tuning</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tuning yang memuat tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem sensor Hall atau back-EMF membaca posisi rotor BLDC diterapkan pada tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tuning. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan tuning") dan subbab berikutnya ("Sintesis sementara mengenai tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan tuning" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem microstepping menghaluskan langkah sampai ±0,1 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian tuning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai tuning dalam tuning</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning diringkas oleh pakem kelompok berikut: microstepping menghaluskan langkah sampai ±0,1 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning dari awal sampai akhir: rumusan soal, penerapan pakem torsi tahan stepper unggul di bawah 300 rpm pada tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tuning. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam tuning" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tuning untuk dipakai pada bab berikutnya, "Teknik analisis terkait encoder feedback". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Teknik analisis terkait encoder feedback</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar encoder feedback; Mekanisme encoder feedback langkah demi langkah; Bukti, data, dan contoh pendukung encoder feedback; Pertanyaan terbuka terkait encoder feedback. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait encoder feedback sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian teknik analisis terkait encoder feedback. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait encoder feedback.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait encoder feedback</li>
    <li>Pokok hubungan dasar encoder feedback pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait encoder feedback diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme encoder feedback langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, encoder feedback meletakkan bekal bagi seluruh rangkaian teknik analisis terkait encoder feedback. Ke depan, hasilnya diteruskan ke "Mekanisme encoder feedback langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan teknik analisis terkait encoder feedback dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada encoder feedback, kekeliruan khas pembaca adalah tertukar antara encoder feedback dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme encoder feedback langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian teknik analisis terkait encoder feedback. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait encoder feedback.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme encoder feedback langkah demi langkah dalam teknik analisis terkait encoder feedback</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait encoder feedback yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait encoder feedback. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar encoder feedback") dan subbab berikutnya ("Bukti, data, dan contoh pendukung encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem microstepping menghaluskan langkah sampai ±0,1 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada encoder feedback ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BLDC berefisiensi 85-90% lewat komutasi elektronik); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian teknik analisis terkait encoder feedback. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait encoder feedback</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung encoder feedback pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait encoder feedback yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait encoder feedback. Ruang subbab sebelumnya ("Mekanisme encoder feedback langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme encoder feedback langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem microstepping menghaluskan langkah sampai ±0,1 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian teknik analisis terkait encoder feedback. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait encoder feedback.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait encoder feedback dalam teknik analisis terkait encoder feedback</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: microstepping menghaluskan langkah sampai ±0,1 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait encoder feedback diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait encoder feedback. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung encoder feedback") dan subbab berikutnya ("Sejarah singkat pemahaman tentang encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan teknik analisis terkait encoder feedback dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian teknik analisis terkait encoder feedback. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok encoder feedback tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang encoder feedback dalam teknik analisis terkait encoder feedback</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait encoder feedback") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian teknik analisis terkait encoder feedback. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam encoder feedback dalam teknik analisis terkait encoder feedback</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait encoder feedback. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait encoder feedback untuk dipakai pada bab berikutnya, "Studi kasus: tuning pada sistem nyata". Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus: tuning pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian tuning dan kedudukannya dalam bab ini; Penerapan tuning pada kasus nyata; Batas keabsahan dan kegagalan model tuning; Teknik pengukuran yang terkait dengan tuning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: tuning pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian tuning dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian studi kasus: tuning pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian tuning dalam studi kasus: tuning pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: sensor Hall atau back-EMF membaca posisi rotor BLDC. Unsur istilah yang menyusunnya (tuning) diurai lebih dulu, sebab kekeliruan pada studi kasus: tuning pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: tuning pada sistem nyata yang memuat tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: tuning pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan tuning pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tuning meletakkan bekal bagi seluruh rangkaian studi kasus: tuning pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan tuning pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem servo berumpan balik encoder dengan kendali PID dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan tuning pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian studi kasus: tuning pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan tuning pada kasus nyata dalam studi kasus: tuning pada sistem nyata</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: torsi tahan stepper unggul di bawah 300 rpm. Unsur istilah yang menyusunnya (tuning) diurai lebih dulu, sebab kekeliruan pada studi kasus: tuning pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: tuning pada sistem nyata. Ruang subbab sebelumnya ("Pengertian tuning dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian tuning dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem servo berumpan balik encoder dengan kendali PID; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tuning rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: tuning pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian studi kasus: tuning pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan tuning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: tuning pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: tuning pada sistem nyata</li>
    <li>Pokok kegagalan model tuning pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (tuning) diurai lebih dulu, sebab kekeliruan pada studi kasus: tuning pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: tuning pada sistem nyata yang memuat tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: tuning pada sistem nyata. Ruang subbab sebelumnya ("Penerapan tuning pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan tuning pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian studi kasus: tuning pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan tuning dalam studi kasus: tuning pada sistem nyata</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Unsur istilah yang menyusunnya (tuning) diurai lebih dulu, sebab kekeliruan pada studi kasus: tuning pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning diringkas oleh pakem kelompok berikut: torsi tahan stepper unggul di bawah 300 rpm. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning dari awal sampai akhir: rumusan soal, penerapan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC pada tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: tuning pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tuning") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tuning" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tuning rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: tuning pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem torsi tahan stepper unggul di bawah 300 rpm, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning secara tepat dalam rangkaian studi kasus: tuning pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam tuning dalam studi kasus: tuning pada sistem nyata</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: BLDC berefisiensi 85-90% lewat komutasi elektronik. Unsur istilah yang menyusunnya (tuning) diurai lebih dulu, sebab kekeliruan pada studi kasus: tuning pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: tuning pada sistem nyata yang memuat tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: tuning pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan tuning" sebagai bekal masuk; tanpa bekal itu, tuning kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: tuning pada sistem nyata untuk dipakai pada bab berikutnya, "Bukti dan data mengenai encoder feedback". Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem servo berumpan balik encoder dengan kendali PID dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Bukti dan data mengenai encoder feedback</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian encoder feedback dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar encoder feedback; Mekanisme encoder feedback langkah demi langkah; Batas keabsahan dan kegagalan model encoder feedback. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai encoder feedback sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian encoder feedback dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian bukti dan data mengenai encoder feedback. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai encoder feedback — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian encoder feedback dalam bukti dan data mengenai encoder feedback</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti encoder feedback sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai encoder feedback. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur encoder feedback diringkas oleh pakem kelompok berikut: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi encoder feedback pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus encoder feedback dari awal sampai akhir: rumusan soal, penerapan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik pada encoder feedback, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data encoder feedback yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang encoder feedback dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, encoder feedback meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai encoder feedback. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil encoder feedback sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian bukti dan data mengenai encoder feedback. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai encoder feedback</li>
    <li>Pokok hubungan dasar encoder feedback pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — encoder feedback — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai encoder feedback, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai encoder feedback diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian encoder feedback dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme encoder feedback langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian encoder feedback dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme encoder feedback langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai encoder feedback dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada encoder feedback, kekeliruan khas pembaca adalah tertukar antara encoder feedback dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme encoder feedback langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian bukti dan data mengenai encoder feedback. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme encoder feedback langkah demi langkah dalam bukti dan data mengenai encoder feedback</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah encoder feedback, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai encoder feedback. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks encoder feedback.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada encoder feedback, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai encoder feedback yang memuat encoder feedback: diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada encoder feedback baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada encoder feedback diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada encoder feedback, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar encoder feedback") dan subbab berikutnya ("Batas keabsahan dan kegagalan model encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem sensor Hall atau back-EMF membaca posisi rotor BLDC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada encoder feedback ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BLDC berefisiensi 85-90% lewat komutasi elektronik); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian bukti dan data mengenai encoder feedback. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai encoder feedback.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai encoder feedback</li>
    <li>Pokok kegagalan model encoder feedback pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai encoder feedback diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai encoder feedback. Ruang subbab sebelumnya ("Mekanisme encoder feedback langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme encoder feedback langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai encoder feedback dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian bukti dan data mengenai encoder feedback. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil encoder feedback dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam encoder feedback dalam bukti dan data mengenai encoder feedback</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — encoder feedback — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai encoder feedback. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: microstepping menghaluskan langkah sampai ±0,1 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai encoder feedback diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem BLDC berefisiensi 85-90% lewat komutasi elektronik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model encoder feedback") dan subbab berikutnya ("Sintesis sementara mengenai encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai encoder feedback", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai encoder feedback dengan pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai encoder feedback</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan encoder feedback secara tepat dalam rangkaian bukti dan data mengenai encoder feedback. Pada akhir subbab, pembaca sanggup membedakan encoder feedback dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai encoder feedback.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai encoder feedback dalam bukti dan data mengenai encoder feedback</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: encoder feedback dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (encoder feedback) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai encoder feedback umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada encoder feedback bertumpu pada pakem kelompok ini: microstepping menghaluskan langkah sampai ±0,1 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal encoder feedback dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai encoder feedback diambil kasus yang memuat encoder feedback, lalu encoder feedback dikerjakan mengikuti pakem torsi tahan stepper unggul di bawah 300 rpm sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data encoder feedback dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga encoder feedback harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai encoder feedback dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam encoder feedback") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam encoder feedback" sebagai bekal masuk; tanpa bekal itu, encoder feedback kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai encoder feedback untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control". Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai encoder feedback dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motor Servo: Closed-Loop Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem microstepping menghaluskan langkah sampai ±0,1 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem microstepping menghaluskan langkah sampai ±0,1 derajat pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Mesin Listrik, Motor, dan Transformator ditopang oleh pakem sensor Hall atau back-EMF membaca posisi rotor BLDC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BLDC berefisiensi 85-90% lewat komutasi elektronik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem torsi tahan stepper unggul di bawah 300 rpm diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BLDC berefisiensi 85-90% lewat komutasi elektronik); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: sensor Hall atau back-EMF membaca posisi rotor BLDC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control dengan pakem BLDC berefisiensi 85-90% lewat komutasi elektronik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: torsi tahan stepper unggul di bawah 300 rpm. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus: servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sensor Hall atau back-EMF membaca posisi rotor BLDC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Mesin Listrik, Motor, dan Transformator, pokok ini bertumpu pada pakem BLDC berefisiensi 85-90% lewat komutasi elektronik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus — servo berumpan balik encoder dengan kendali PID. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: BLDC berefisiensi 85-90% lewat komutasi elektronik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem microstepping menghaluskan langkah sampai ±0,1 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus. Dalam susunan cabang Mesin Listrik, Motor, dan Transformator, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: motor Servo: Closed-Loop Control dengan pakem stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>
