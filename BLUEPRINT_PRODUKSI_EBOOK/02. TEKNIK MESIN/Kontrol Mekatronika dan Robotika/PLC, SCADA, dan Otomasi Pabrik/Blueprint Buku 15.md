<h1>Tangga yang Hidup: Ladder Diagram dan Interlock Dasar</h1>

<h2>Daftar Bab Buku 15</h2>

<p><strong>Batas Cakupan:</strong> Bahasa ladder diagram (LD) sesuai IEC 61131-3:2013; instruksi bit: kontak terbuka/tertutup, koil, set/reset; timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD); master control relay dan interlock (saling kunci); rangkaian praktis: start/stop dengan seal-in, interlock motor maju/mundur, timer bintang–segitiga tingkat pengantar; konvensi penamaan tag. TIDAK membahas bahasa pemrograman lain (milik Buku 16 (Kontrol Mekatronika dan Robotika)), tidak membahas instruksi aritmatika dan gerak (milik Buku 17 (Kontrol Mekatronika dan Robotika)), dan tidak membahas keselamatan fungsional mesin dan E-Stop (milik Buku 22 (Kontrol Mekatronika dan Robotika))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: tangga yang Hidup: Ladder Diagram dan Interlock Dasar untuk dipakai pada bab berikutnya, "Mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013; Penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata; Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013; Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Pokok hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 meletakkan bekal bagi seluruh rangkaian mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ke depan, hasilnya diteruskan ke "Penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (bahasa ladder diagram (LD) sesuai IEC 61131-3:2013) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") dan subbab berikutnya ("Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Pokok kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Pada akhir subbab, pembaca sanggup membedakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") dan subbab berikutnya ("Sintesis sementara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (bahasa ladder diagram (LD) sesuai IEC 61131-3:2013) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 untuk dipakai pada bab berikutnya, "Pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013; Mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah; Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013; Salah tafsir yang lazim mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Pada akhir subbab, pembaca sanggup membedakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Pokok hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (bahasa ladder diagram (LD) sesuai IEC 61131-3:2013) diurai lebih dulu, sebab kekeliruan pada pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab berikutnya ("Mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 meletakkan bekal bagi seluruh rangkaian pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ke depan, hasilnya diteruskan ke "Mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") dan subbab berikutnya ("Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Pokok kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Pada akhir subbab, pembaca sanggup membedakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") dan subbab berikutnya ("Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Pada akhir subbab, pembaca sanggup membedakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (bahasa ladder diagram (LD) sesuai IEC 61131-3:2013) diurai lebih dulu, sebab kekeliruan pada pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diambil kasus yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Pada akhir subbab, pembaca sanggup membedakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (bahasa ladder diagram (LD) sesuai IEC 61131-3:2013) diurai lebih dulu, sebab kekeliruan pada pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diambil kasus yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 untuk dipakai pada bab berikutnya, "Pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD); Penerapan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada kasus nyata; Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD); Salah tafsir yang lazim mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok timer (TON tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok hubungan dasar timer (TON pada subbab ini</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — timer (TON; counter (CTU; CTUD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) yang memuat timer (TON: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada timer (TON diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Ruang subbab berikutnya ("Penerapan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) meletakkan bekal bagi seluruh rangkaian pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Ke depan, hasilnya diteruskan ke "Penerapan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok timer (TON tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan timer (TON dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — timer (TON; counter (CTU; CTUD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diambil kasus yang memuat timer (TON, lalu timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data timer (TON dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), kekeliruan khas pembaca adalah tertukar antara timer (TON dan counter (CTU, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Pada akhir subbab, pembaca sanggup membedakan timer (TON dari counter (CTU dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok kegagalan model timer (TON pada subbab ini</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (timer (TON; counter (CTU; CTUD)) diurai lebih dulu, sebab kekeliruan pada pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) yang memuat timer (TON: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada timer (TON diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Ruang subbab sebelumnya ("Penerapan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok timer (TON tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai timer (TON dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — timer (TON; counter (CTU; CTUD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus timer (TON dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data timer (TON yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") dan subbab berikutnya ("Pertanyaan terbuka terkait timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem interlock dan relai keselamatan terpisah dari logika proses biasa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil timer (TON dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait timer (TON dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (timer (TON; counter (CTU; CTUD)) diurai lebih dulu, sebab kekeliruan pada pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus timer (TON dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data timer (TON yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil timer (TON dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan timer (TON dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — timer (TON; counter (CTU; CTUD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus timer (TON dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data timer (TON yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") dan subbab berikutnya ("Sintesis sementara mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem interlock dan relai keselamatan terpisah dari logika proses biasa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil timer (TON dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai timer (TON dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — timer (TON; counter (CTU; CTUD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diambil kasus yang memuat timer (TON, lalu timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data timer (TON dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) untuk dipakai pada bab berikutnya, "Teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian instruksi bit: kontak terbuka/tertutup, koil, set/reset dan kedudukannya dalam bab ini; Mekanisme instruksi bit: kontak terbuka/tertutup, koil, set/reset langkah demi langkah; Penerapan instruksi bit: kontak terbuka/tertutup, koil, set/reset pada kasus nyata; Pertanyaan terbuka terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian instruksi bit: kontak terbuka/tertutup, koil, set/reset dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Pada akhir subbab, pembaca sanggup membedakan instruksi bit: kontak terbuka/tertutup dari koil dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian instruksi bit: kontak terbuka/tertutup dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok koil pada subbab ini</li>
    <li>Pokok set/reset pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah instruksi bit: kontak terbuka/tertutup, koil, set/reset, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Istilah penyusunnya — instruksi bit: kontak terbuka/tertutup; koil; set/reset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks instruksi bit: kontak terbuka/tertutup, koil, set/reset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset yang memuat instruksi bit: kontak terbuka/tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada instruksi bit: kontak terbuka/tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Ruang subbab berikutnya ("Mekanisme instruksi bit: kontak terbuka/tertutup, koil, set/reset langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, instruksi bit: kontak terbuka/tertutup, koil, set/reset meletakkan bekal bagi seluruh rangkaian teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Ke depan, hasilnya diteruskan ke "Mekanisme instruksi bit: kontak terbuka/tertutup, koil, set/reset langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme instruksi bit: kontak terbuka/tertutup, koil, set/reset langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok instruksi bit: kontak terbuka/tertutup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme instruksi bit: kontak terbuka/tertutup dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok koil pada subbab ini</li>
    <li>Pokok set/reset langkah demi langkah pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instruksi bit: kontak terbuka/tertutup, koil, set/reset sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — instruksi bit: kontak terbuka/tertutup; koil; set/reset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instruksi bit: kontak terbuka/tertutup, koil, set/reset diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instruksi bit: kontak terbuka/tertutup, koil, set/reset pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instruksi bit: kontak terbuka/tertutup dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instruksi bit: kontak terbuka/tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian instruksi bit: kontak terbuka/tertutup, koil, set/reset dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan instruksi bit: kontak terbuka/tertutup, koil, set/reset pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian instruksi bit: kontak terbuka/tertutup, koil, set/reset dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, instruksi bit: kontak terbuka/tertutup, koil, set/reset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan instruksi bit: kontak terbuka/tertutup, koil, set/reset pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instruksi bit: kontak terbuka/tertutup, koil, set/reset sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada instruksi bit: kontak terbuka/tertutup, koil, set/reset rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan instruksi bit: kontak terbuka/tertutup, koil, set/reset pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instruksi bit: kontak terbuka/tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan instruksi bit: kontak terbuka/tertutup dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok koil pada subbab ini</li>
    <li>Pokok set/reset pada kasus nyata pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instruksi bit: kontak terbuka/tertutup, koil, set/reset sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Istilah penyusunnya — instruksi bit: kontak terbuka/tertutup; koil; set/reset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instruksi bit: kontak terbuka/tertutup, koil, set/reset diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instruksi bit: kontak terbuka/tertutup, koil, set/reset pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instruksi bit: kontak terbuka/tertutup dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instruksi bit: kontak terbuka/tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Ruang subbab sebelumnya ("Mekanisme instruksi bit: kontak terbuka/tertutup, koil, set/reset langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme instruksi bit: kontak terbuka/tertutup, koil, set/reset langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, instruksi bit: kontak terbuka/tertutup, koil, set/reset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instruksi bit: kontak terbuka/tertutup, koil, set/reset sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada instruksi bit: kontak terbuka/tertutup, koil, set/reset rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem interlock dan relai keselamatan terpisah dari logika proses biasa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil instruksi bit: kontak terbuka/tertutup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait instruksi bit: kontak terbuka/tertutup dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok koil pada subbab ini</li>
    <li>Pokok set/reset pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah instruksi bit: kontak terbuka/tertutup, koil, set/reset, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — instruksi bit: kontak terbuka/tertutup; koil; set/reset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks instruksi bit: kontak terbuka/tertutup, koil, set/reset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset yang memuat instruksi bit: kontak terbuka/tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada instruksi bit: kontak terbuka/tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan instruksi bit: kontak terbuka/tertutup, koil, set/reset pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan instruksi bit: kontak terbuka/tertutup, koil, set/reset pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, instruksi bit: kontak terbuka/tertutup, koil, set/reset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instruksi bit: kontak terbuka/tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang instruksi bit: kontak terbuka/tertutup dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok koil pada subbab ini</li>
    <li>Pokok set/reset pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: instruksi bit: kontak terbuka/tertutup, koil, set/reset dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — instruksi bit: kontak terbuka/tertutup; koil; set/reset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada instruksi bit: kontak terbuka/tertutup, koil, set/reset bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal instruksi bit: kontak terbuka/tertutup, koil, set/reset dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset diambil kasus yang memuat instruksi bit: kontak terbuka/tertutup, lalu instruksi bit: kontak terbuka/tertutup, koil, set/reset dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data instruksi bit: kontak terbuka/tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga instruksi bit: kontak terbuka/tertutup, koil, set/reset harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam instruksi bit: kontak terbuka/tertutup, koil, set/reset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset" sebagai bekal masuk; tanpa bekal itu, instruksi bit: kontak terbuka/tertutup, koil, set/reset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam instruksi bit: kontak terbuka/tertutup, koil, set/reset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam instruksi bit: kontak terbuka/tertutup, koil, set/reset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instruksi bit: kontak terbuka/tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam instruksi bit: kontak terbuka/tertutup dalam teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok koil pada subbab ini</li>
    <li>Pokok set/reset pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah instruksi bit: kontak terbuka/tertutup, koil, set/reset, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (instruksi bit: kontak terbuka/tertutup; koil; set/reset) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks instruksi bit: kontak terbuka/tertutup, koil, set/reset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset yang memuat instruksi bit: kontak terbuka/tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada instruksi bit: kontak terbuka/tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset" sebagai bekal masuk; tanpa bekal itu, instruksi bit: kontak terbuka/tertutup, koil, set/reset kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait instruksi bit: kontak terbuka/tertutup, koil, set/reset untuk dipakai pada bab berikutnya, "Pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian rangkaian praktis: start/stop dengan seal-in, interlock motor dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar rangkaian praktis: start/stop dengan seal-in, interlock motor; Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah; Bukti, data, dan contoh pendukung rangkaian praktis: start/stop dengan seal-in, interlock motor. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian rangkaian praktis: start/stop dengan seal-in, interlock motor dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rangkaian praktis: start/stop dengan seal-in tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian rangkaian praktis: start/stop dengan seal-in dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rangkaian praktis: start/stop dengan seal-in, interlock motor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (rangkaian praktis: start/stop dengan seal-in; interlock motor) diurai lebih dulu, sebab kekeliruan pada pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rangkaian praktis: start/stop dengan seal-in, interlock motor bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rangkaian praktis: start/stop dengan seal-in, interlock motor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor diambil kasus yang memuat rangkaian praktis: start/stop dengan seal-in, lalu rangkaian praktis: start/stop dengan seal-in, interlock motor dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rangkaian praktis: start/stop dengan seal-in dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rangkaian praktis: start/stop dengan seal-in, interlock motor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rangkaian praktis: start/stop dengan seal-in, interlock motor meletakkan bekal bagi seluruh rangkaian pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar rangkaian praktis: start/stop dengan seal-in, interlock motor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar rangkaian praktis: start/stop dengan seal-in, interlock motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Pada akhir subbab, pembaca sanggup membedakan rangkaian praktis: start/stop dengan seal-in dari interlock motor dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok hubungan dasar rangkaian praktis: start/stop dengan seal-in pada subbab ini</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rangkaian praktis: start/stop dengan seal-in, interlock motor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — rangkaian praktis: start/stop dengan seal-in; interlock motor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rangkaian praktis: start/stop dengan seal-in, interlock motor diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rangkaian praktis: start/stop dengan seal-in, interlock motor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rangkaian praktis: start/stop dengan seal-in dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada rangkaian praktis: start/stop dengan seal-in, interlock motor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rangkaian praktis: start/stop dengan seal-in yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rangkaian praktis: start/stop dengan seal-in, interlock motor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Ruang subbab sebelumnya ("Pengertian rangkaian praktis: start/stop dengan seal-in, interlock motor dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian rangkaian praktis: start/stop dengan seal-in, interlock motor dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rangkaian praktis: start/stop dengan seal-in, interlock motor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada rangkaian praktis: start/stop dengan seal-in, interlock motor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Pada akhir subbab, pembaca sanggup membedakan rangkaian praktis: start/stop dengan seal-in dari interlock motor dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme rangkaian praktis: start/stop dengan seal-in dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor langkah demi langkah pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rangkaian praktis: start/stop dengan seal-in, interlock motor, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — rangkaian praktis: start/stop dengan seal-in; interlock motor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rangkaian praktis: start/stop dengan seal-in, interlock motor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rangkaian praktis: start/stop dengan seal-in, interlock motor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor yang memuat rangkaian praktis: start/stop dengan seal-in: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada rangkaian praktis: start/stop dengan seal-in, interlock motor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rangkaian praktis: start/stop dengan seal-in diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rangkaian praktis: start/stop dengan seal-in, interlock motor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar rangkaian praktis: start/stop dengan seal-in, interlock motor") dan subbab berikutnya ("Bukti, data, dan contoh pendukung rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar rangkaian praktis: start/stop dengan seal-in, interlock motor" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung rangkaian praktis: start/stop dengan seal-in, interlock motor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada rangkaian praktis: start/stop dengan seal-in, interlock motor ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (siklus scan PLC: baca input, eksekusi logika, tulis output); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung rangkaian praktis: start/stop dengan seal-in, interlock motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rangkaian praktis: start/stop dengan seal-in — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung rangkaian praktis: start/stop dengan seal-in pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rangkaian praktis: start/stop dengan seal-in, interlock motor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — rangkaian praktis: start/stop dengan seal-in; interlock motor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rangkaian praktis: start/stop dengan seal-in, interlock motor bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rangkaian praktis: start/stop dengan seal-in, interlock motor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor diambil kasus yang memuat rangkaian praktis: start/stop dengan seal-in, lalu rangkaian praktis: start/stop dengan seal-in, interlock motor dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rangkaian praktis: start/stop dengan seal-in dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rangkaian praktis: start/stop dengan seal-in, interlock motor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah") dan subbab berikutnya ("Penerapan rangkaian praktis: start/stop dengan seal-in, interlock motor pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan rangkaian praktis: start/stop dengan seal-in, interlock motor pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan rangkaian praktis: start/stop dengan seal-in, interlock motor pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rangkaian praktis: start/stop dengan seal-in dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan rangkaian praktis: start/stop dengan seal-in dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor pada kasus nyata pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rangkaian praktis: start/stop dengan seal-in, interlock motor, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (rangkaian praktis: start/stop dengan seal-in; interlock motor) diurai lebih dulu, sebab kekeliruan pada pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rangkaian praktis: start/stop dengan seal-in, interlock motor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rangkaian praktis: start/stop dengan seal-in, interlock motor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor yang memuat rangkaian praktis: start/stop dengan seal-in: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada rangkaian praktis: start/stop dengan seal-in, interlock motor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rangkaian praktis: start/stop dengan seal-in diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rangkaian praktis: start/stop dengan seal-in, interlock motor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung rangkaian praktis: start/stop dengan seal-in, interlock motor") dan subbab berikutnya ("Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung rangkaian praktis: start/stop dengan seal-in, interlock motor" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada rangkaian praktis: start/stop dengan seal-in, interlock motor ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Pada akhir subbab, pembaca sanggup membedakan rangkaian praktis: start/stop dengan seal-in dari interlock motor dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok kegagalan model rangkaian praktis: start/stop dengan seal-in pada subbab ini</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rangkaian praktis: start/stop dengan seal-in, interlock motor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (rangkaian praktis: start/stop dengan seal-in; interlock motor) diurai lebih dulu, sebab kekeliruan pada pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rangkaian praktis: start/stop dengan seal-in, interlock motor bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rangkaian praktis: start/stop dengan seal-in, interlock motor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor diambil kasus yang memuat rangkaian praktis: start/stop dengan seal-in, lalu rangkaian praktis: start/stop dengan seal-in, interlock motor dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rangkaian praktis: start/stop dengan seal-in dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rangkaian praktis: start/stop dengan seal-in, interlock motor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Ruang subbab sebelumnya ("Penerapan rangkaian praktis: start/stop dengan seal-in, interlock motor pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan rangkaian praktis: start/stop dengan seal-in, interlock motor pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Salah tafsir yang lazim mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rangkaian praktis: start/stop dengan seal-in tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai rangkaian praktis: start/stop dengan seal-in dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rangkaian praktis: start/stop dengan seal-in, interlock motor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (rangkaian praktis: start/stop dengan seal-in; interlock motor) diurai lebih dulu, sebab kekeliruan pada pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rangkaian praktis: start/stop dengan seal-in, interlock motor bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rangkaian praktis: start/stop dengan seal-in, interlock motor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor diambil kasus yang memuat rangkaian praktis: start/stop dengan seal-in, lalu rangkaian praktis: start/stop dengan seal-in, interlock motor dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rangkaian praktis: start/stop dengan seal-in dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rangkaian praktis: start/stop dengan seal-in, interlock motor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: rangkaian praktis: start/stop dengan seal-in, interlock motor dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada rangkaian praktis: start/stop dengan seal-in, interlock motor, kekeliruan khas pembaca adalah tertukar antara rangkaian praktis: start/stop dengan seal-in dan interlock motor, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian instruksi bit: kontak terbuka/tertutup, koil, set/reset dan kedudukannya dalam bab ini; Mekanisme instruksi bit: kontak terbuka/tertutup, koil, set/reset langkah demi langkah; Bukti, data, dan contoh pendukung instruksi bit: kontak terbuka/tertutup, koil, set/reset; Penerapan instruksi bit: kontak terbuka/tertutup, koil, set/reset pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian instruksi bit: kontak terbuka/tertutup, koil, set/reset dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil instruksi bit: kontak terbuka/tertutup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian instruksi bit: kontak terbuka/tertutup dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok koil pada subbab ini</li>
    <li>Pokok set/reset pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instruksi bit: kontak terbuka/tertutup, koil, set/reset sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Istilah penyusunnya — instruksi bit: kontak terbuka/tertutup; koil; set/reset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instruksi bit: kontak terbuka/tertutup, koil, set/reset diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instruksi bit: kontak terbuka/tertutup, koil, set/reset pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instruksi bit: kontak terbuka/tertutup dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instruksi bit: kontak terbuka/tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme instruksi bit: kontak terbuka/tertutup, koil, set/reset langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, instruksi bit: kontak terbuka/tertutup, koil, set/reset meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Ke depan, hasilnya diteruskan ke "Mekanisme instruksi bit: kontak terbuka/tertutup, koil, set/reset langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instruksi bit: kontak terbuka/tertutup, koil, set/reset sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme instruksi bit: kontak terbuka/tertutup, koil, set/reset langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Pada akhir subbab, pembaca sanggup membedakan instruksi bit: kontak terbuka/tertutup dari koil dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme instruksi bit: kontak terbuka/tertutup dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok koil pada subbab ini</li>
    <li>Pokok set/reset langkah demi langkah pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instruksi bit: kontak terbuka/tertutup, koil, set/reset sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — instruksi bit: kontak terbuka/tertutup; koil; set/reset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instruksi bit: kontak terbuka/tertutup, koil, set/reset diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instruksi bit: kontak terbuka/tertutup, koil, set/reset pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instruksi bit: kontak terbuka/tertutup dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instruksi bit: kontak terbuka/tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Ruang subbab sebelumnya ("Pengertian instruksi bit: kontak terbuka/tertutup, koil, set/reset dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung instruksi bit: kontak terbuka/tertutup, koil, set/reset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian instruksi bit: kontak terbuka/tertutup, koil, set/reset dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, instruksi bit: kontak terbuka/tertutup, koil, set/reset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung instruksi bit: kontak terbuka/tertutup, koil, set/reset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instruksi bit: kontak terbuka/tertutup, koil, set/reset sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada instruksi bit: kontak terbuka/tertutup, koil, set/reset rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung instruksi bit: kontak terbuka/tertutup, koil, set/reset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Pada akhir subbab, pembaca sanggup membedakan instruksi bit: kontak terbuka/tertutup dari koil dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung instruksi bit: kontak terbuka/tertutup pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: instruksi bit: kontak terbuka/tertutup, koil, set/reset dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — instruksi bit: kontak terbuka/tertutup; koil; set/reset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada instruksi bit: kontak terbuka/tertutup, koil, set/reset bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal instruksi bit: kontak terbuka/tertutup, koil, set/reset dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset diambil kasus yang memuat instruksi bit: kontak terbuka/tertutup, lalu instruksi bit: kontak terbuka/tertutup, koil, set/reset dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data instruksi bit: kontak terbuka/tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga instruksi bit: kontak terbuka/tertutup, koil, set/reset harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Ruang subbab sebelumnya ("Mekanisme instruksi bit: kontak terbuka/tertutup, koil, set/reset langkah demi langkah") dan subbab berikutnya ("Penerapan instruksi bit: kontak terbuka/tertutup, koil, set/reset pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme instruksi bit: kontak terbuka/tertutup, koil, set/reset langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, instruksi bit: kontak terbuka/tertutup, koil, set/reset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan instruksi bit: kontak terbuka/tertutup, koil, set/reset pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan instruksi bit: kontak terbuka/tertutup, koil, set/reset pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instruksi bit: kontak terbuka/tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan instruksi bit: kontak terbuka/tertutup dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok koil pada subbab ini</li>
    <li>Pokok set/reset pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: instruksi bit: kontak terbuka/tertutup, koil, set/reset dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (instruksi bit: kontak terbuka/tertutup; koil; set/reset) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada instruksi bit: kontak terbuka/tertutup, koil, set/reset bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal instruksi bit: kontak terbuka/tertutup, koil, set/reset dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset diambil kasus yang memuat instruksi bit: kontak terbuka/tertutup, lalu instruksi bit: kontak terbuka/tertutup, koil, set/reset dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data instruksi bit: kontak terbuka/tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga instruksi bit: kontak terbuka/tertutup, koil, set/reset harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung instruksi bit: kontak terbuka/tertutup, koil, set/reset") dan subbab berikutnya ("Salah tafsir yang lazim mengenai instruksi bit: kontak terbuka/tertutup, koil, set/reset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung instruksi bit: kontak terbuka/tertutup, koil, set/reset" sebagai bekal masuk; tanpa bekal itu, instruksi bit: kontak terbuka/tertutup, koil, set/reset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai instruksi bit: kontak terbuka/tertutup, koil, set/reset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, kekeliruan khas pembaca adalah tertukar antara instruksi bit: kontak terbuka/tertutup dan koil, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai instruksi bit: kontak terbuka/tertutup, koil, set/reset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok instruksi bit: kontak terbuka/tertutup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai instruksi bit: kontak terbuka/tertutup dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok koil pada subbab ini</li>
    <li>Pokok set/reset pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah instruksi bit: kontak terbuka/tertutup, koil, set/reset, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — instruksi bit: kontak terbuka/tertutup; koil; set/reset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks instruksi bit: kontak terbuka/tertutup, koil, set/reset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset yang memuat instruksi bit: kontak terbuka/tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada instruksi bit: kontak terbuka/tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan instruksi bit: kontak terbuka/tertutup, koil, set/reset pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan instruksi bit: kontak terbuka/tertutup, koil, set/reset pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, instruksi bit: kontak terbuka/tertutup, koil, set/reset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada instruksi bit: kontak terbuka/tertutup, koil, set/reset ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (interlock dan relai keselamatan terpisah dari logika proses biasa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instruksi bit: kontak terbuka/tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang instruksi bit: kontak terbuka/tertutup dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok koil pada subbab ini</li>
    <li>Pokok set/reset pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah instruksi bit: kontak terbuka/tertutup, koil, set/reset, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — instruksi bit: kontak terbuka/tertutup; koil; set/reset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks instruksi bit: kontak terbuka/tertutup, koil, set/reset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset yang memuat instruksi bit: kontak terbuka/tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada instruksi bit: kontak terbuka/tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai instruksi bit: kontak terbuka/tertutup, koil, set/reset") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan instruksi bit: kontak terbuka/tertutup, koil, set/reset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai instruksi bit: kontak terbuka/tertutup, koil, set/reset" sebagai bekal masuk; tanpa bekal itu, instruksi bit: kontak terbuka/tertutup, koil, set/reset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan instruksi bit: kontak terbuka/tertutup, koil, set/reset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan instruksi bit: kontak terbuka/tertutup, koil, set/reset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instruksi bit: kontak terbuka/tertutup, koil, set/reset secara tepat dalam rangkaian perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil instruksi bit: kontak terbuka/tertutup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan instruksi bit: kontak terbuka/tertutup dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset</li>
    <li>Pokok koil pada subbab ini</li>
    <li>Pokok set/reset pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instruksi bit: kontak terbuka/tertutup, koil, set/reset sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — instruksi bit: kontak terbuka/tertutup; koil; set/reset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instruksi bit: kontak terbuka/tertutup, koil, set/reset diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instruksi bit: kontak terbuka/tertutup, koil, set/reset pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instruksi bit: kontak terbuka/tertutup dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada instruksi bit: kontak terbuka/tertutup, koil, set/reset, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instruksi bit: kontak terbuka/tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang instruksi bit: kontak terbuka/tertutup, koil, set/reset" sebagai bekal masuk; tanpa bekal itu, instruksi bit: kontak terbuka/tertutup, koil, set/reset kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset untuk dipakai pada bab berikutnya, "Model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instruksi bit: kontak terbuka/tertutup, koil, set/reset sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada instruksi bit: kontak terbuka/tertutup, koil, set/reset rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami instruksi bit: kontak terbuka/tertutup, koil, set/reset. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013; Mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah; Penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata; Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Pokok hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 meletakkan bekal bagi seluruh rangkaian model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ke depan, hasilnya diteruskan ke "Mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (bahasa ladder diagram (LD) sesuai IEC 61131-3:2013) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") dan subbab berikutnya ("Penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (bahasa ladder diagram (LD) sesuai IEC 61131-3:2013) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Pokok kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (bahasa ladder diagram (LD) sesuai IEC 61131-3:2013) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Pada akhir subbab, pembaca sanggup membedakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diambil kasus yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah; Penerapan rangkaian praktis: start/stop dengan seal-in, interlock motor pada kasus nyata; Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor; Sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Pada akhir subbab, pembaca sanggup membedakan rangkaian praktis: start/stop dengan seal-in dari interlock motor dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme rangkaian praktis: start/stop dengan seal-in dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rangkaian praktis: start/stop dengan seal-in, interlock motor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — rangkaian praktis: start/stop dengan seal-in; interlock motor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rangkaian praktis: start/stop dengan seal-in, interlock motor bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rangkaian praktis: start/stop dengan seal-in, interlock motor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor diambil kasus yang memuat rangkaian praktis: start/stop dengan seal-in, lalu rangkaian praktis: start/stop dengan seal-in, interlock motor dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rangkaian praktis: start/stop dengan seal-in dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rangkaian praktis: start/stop dengan seal-in, interlock motor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Ruang subbab berikutnya ("Penerapan rangkaian praktis: start/stop dengan seal-in, interlock motor pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rangkaian praktis: start/stop dengan seal-in, interlock motor meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Ke depan, hasilnya diteruskan ke "Penerapan rangkaian praktis: start/stop dengan seal-in, interlock motor pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada rangkaian praktis: start/stop dengan seal-in, interlock motor, kekeliruan khas pembaca adalah tertukar antara rangkaian praktis: start/stop dengan seal-in dan interlock motor, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan rangkaian praktis: start/stop dengan seal-in, interlock motor pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rangkaian praktis: start/stop dengan seal-in — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan rangkaian praktis: start/stop dengan seal-in dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor pada kasus nyata pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rangkaian praktis: start/stop dengan seal-in, interlock motor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — rangkaian praktis: start/stop dengan seal-in; interlock motor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rangkaian praktis: start/stop dengan seal-in, interlock motor diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rangkaian praktis: start/stop dengan seal-in, interlock motor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rangkaian praktis: start/stop dengan seal-in dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada rangkaian praktis: start/stop dengan seal-in, interlock motor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rangkaian praktis: start/stop dengan seal-in yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rangkaian praktis: start/stop dengan seal-in, interlock motor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Ruang subbab sebelumnya ("Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rangkaian praktis: start/stop dengan seal-in, interlock motor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada rangkaian praktis: start/stop dengan seal-in, interlock motor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rangkaian praktis: start/stop dengan seal-in — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok kegagalan model rangkaian praktis: start/stop dengan seal-in pada subbab ini</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rangkaian praktis: start/stop dengan seal-in, interlock motor, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — rangkaian praktis: start/stop dengan seal-in; interlock motor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rangkaian praktis: start/stop dengan seal-in, interlock motor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rangkaian praktis: start/stop dengan seal-in, interlock motor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor yang memuat rangkaian praktis: start/stop dengan seal-in: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada rangkaian praktis: start/stop dengan seal-in, interlock motor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rangkaian praktis: start/stop dengan seal-in diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rangkaian praktis: start/stop dengan seal-in, interlock motor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Ruang subbab sebelumnya ("Penerapan rangkaian praktis: start/stop dengan seal-in, interlock motor pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan rangkaian praktis: start/stop dengan seal-in, interlock motor pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in, interlock motor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in, interlock motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rangkaian praktis: start/stop dengan seal-in tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rangkaian praktis: start/stop dengan seal-in, interlock motor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — rangkaian praktis: start/stop dengan seal-in; interlock motor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rangkaian praktis: start/stop dengan seal-in, interlock motor bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rangkaian praktis: start/stop dengan seal-in, interlock motor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor diambil kasus yang memuat rangkaian praktis: start/stop dengan seal-in, lalu rangkaian praktis: start/stop dengan seal-in, interlock motor dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rangkaian praktis: start/stop dengan seal-in dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rangkaian praktis: start/stop dengan seal-in, interlock motor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor") dan subbab berikutnya ("Sintesis sementara mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Pada akhir subbab, pembaca sanggup membedakan rangkaian praktis: start/stop dengan seal-in dari interlock motor dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai rangkaian praktis: start/stop dengan seal-in dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rangkaian praktis: start/stop dengan seal-in, interlock motor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — rangkaian praktis: start/stop dengan seal-in; interlock motor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rangkaian praktis: start/stop dengan seal-in, interlock motor bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rangkaian praktis: start/stop dengan seal-in, interlock motor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor diambil kasus yang memuat rangkaian praktis: start/stop dengan seal-in, lalu rangkaian praktis: start/stop dengan seal-in, interlock motor dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rangkaian praktis: start/stop dengan seal-in dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rangkaian praktis: start/stop dengan seal-in, interlock motor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in, interlock motor" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang rangkaian praktis: start/stop dengan seal-in, interlock motor dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian rangkaian praktis: start/stop dengan seal-in, interlock motor dan kedudukannya dalam bab ini; Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah; Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor; Salah tafsir yang lazim mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian rangkaian praktis: start/stop dengan seal-in, interlock motor dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Pada akhir subbab, pembaca sanggup membedakan rangkaian praktis: start/stop dengan seal-in dari interlock motor dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian rangkaian praktis: start/stop dengan seal-in dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rangkaian praktis: start/stop dengan seal-in, interlock motor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (rangkaian praktis: start/stop dengan seal-in; interlock motor) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rangkaian praktis: start/stop dengan seal-in, interlock motor bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rangkaian praktis: start/stop dengan seal-in, interlock motor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor diambil kasus yang memuat rangkaian praktis: start/stop dengan seal-in, lalu rangkaian praktis: start/stop dengan seal-in, interlock motor dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rangkaian praktis: start/stop dengan seal-in dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rangkaian praktis: start/stop dengan seal-in, interlock motor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, rangkaian praktis: start/stop dengan seal-in, interlock motor meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Ke depan, hasilnya diteruskan ke "Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil rangkaian praktis: start/stop dengan seal-in dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme rangkaian praktis: start/stop dengan seal-in dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rangkaian praktis: start/stop dengan seal-in, interlock motor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — rangkaian praktis: start/stop dengan seal-in; interlock motor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rangkaian praktis: start/stop dengan seal-in, interlock motor bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rangkaian praktis: start/stop dengan seal-in, interlock motor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor diambil kasus yang memuat rangkaian praktis: start/stop dengan seal-in, lalu rangkaian praktis: start/stop dengan seal-in, interlock motor dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rangkaian praktis: start/stop dengan seal-in dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rangkaian praktis: start/stop dengan seal-in, interlock motor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian rangkaian praktis: start/stop dengan seal-in, interlock motor dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian rangkaian praktis: start/stop dengan seal-in, interlock motor dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada rangkaian praktis: start/stop dengan seal-in, interlock motor, kekeliruan khas pembaca adalah tertukar antara rangkaian praktis: start/stop dengan seal-in dan interlock motor, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rangkaian praktis: start/stop dengan seal-in — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok kegagalan model rangkaian praktis: start/stop dengan seal-in pada subbab ini</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rangkaian praktis: start/stop dengan seal-in, interlock motor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — rangkaian praktis: start/stop dengan seal-in; interlock motor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rangkaian praktis: start/stop dengan seal-in, interlock motor diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rangkaian praktis: start/stop dengan seal-in, interlock motor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rangkaian praktis: start/stop dengan seal-in dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada rangkaian praktis: start/stop dengan seal-in, interlock motor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rangkaian praktis: start/stop dengan seal-in yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rangkaian praktis: start/stop dengan seal-in, interlock motor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Ruang subbab sebelumnya ("Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme rangkaian praktis: start/stop dengan seal-in, interlock motor langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rangkaian praktis: start/stop dengan seal-in, interlock motor sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok rangkaian praktis: start/stop dengan seal-in tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai rangkaian praktis: start/stop dengan seal-in dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti rangkaian praktis: start/stop dengan seal-in, interlock motor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — rangkaian praktis: start/stop dengan seal-in; interlock motor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur rangkaian praktis: start/stop dengan seal-in, interlock motor diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi rangkaian praktis: start/stop dengan seal-in, interlock motor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus rangkaian praktis: start/stop dengan seal-in dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada rangkaian praktis: start/stop dengan seal-in, interlock motor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data rangkaian praktis: start/stop dengan seal-in yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang rangkaian praktis: start/stop dengan seal-in, interlock motor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor") dan subbab berikutnya ("Sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model rangkaian praktis: start/stop dengan seal-in, interlock motor" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in, interlock motor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil rangkaian praktis: start/stop dengan seal-in, interlock motor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada rangkaian praktis: start/stop dengan seal-in, interlock motor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in, interlock motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rangkaian praktis: start/stop dengan seal-in — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rangkaian praktis: start/stop dengan seal-in, interlock motor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (rangkaian praktis: start/stop dengan seal-in; interlock motor) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rangkaian praktis: start/stop dengan seal-in, interlock motor bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rangkaian praktis: start/stop dengan seal-in, interlock motor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor diambil kasus yang memuat rangkaian praktis: start/stop dengan seal-in, lalu rangkaian praktis: start/stop dengan seal-in, interlock motor dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rangkaian praktis: start/stop dengan seal-in dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rangkaian praktis: start/stop dengan seal-in, interlock motor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam rangkaian praktis: start/stop dengan seal-in, interlock motor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam rangkaian praktis: start/stop dengan seal-in, interlock motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Pada akhir subbab, pembaca sanggup membedakan rangkaian praktis: start/stop dengan seal-in dari interlock motor dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam rangkaian praktis: start/stop dengan seal-in dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: rangkaian praktis: start/stop dengan seal-in, interlock motor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — rangkaian praktis: start/stop dengan seal-in; interlock motor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada rangkaian praktis: start/stop dengan seal-in, interlock motor bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal rangkaian praktis: start/stop dengan seal-in, interlock motor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor diambil kasus yang memuat rangkaian praktis: start/stop dengan seal-in, lalu rangkaian praktis: start/stop dengan seal-in, interlock motor dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data rangkaian praktis: start/stop dengan seal-in dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga rangkaian praktis: start/stop dengan seal-in, interlock motor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in, interlock motor") dan subbab berikutnya ("Sintesis sementara mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang rangkaian praktis: start/stop dengan seal-in, interlock motor" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai rangkaian praktis: start/stop dengan seal-in, interlock motor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan rangkaian praktis: start/stop dengan seal-in, interlock motor secara tepat dalam rangkaian besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai rangkaian praktis: start/stop dengan seal-in — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai rangkaian praktis: start/stop dengan seal-in dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor</li>
    <li>Pokok interlock motor pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah rangkaian praktis: start/stop dengan seal-in, interlock motor, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — rangkaian praktis: start/stop dengan seal-in; interlock motor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks rangkaian praktis: start/stop dengan seal-in, interlock motor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada rangkaian praktis: start/stop dengan seal-in, interlock motor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor yang memuat rangkaian praktis: start/stop dengan seal-in: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada rangkaian praktis: start/stop dengan seal-in, interlock motor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada rangkaian praktis: start/stop dengan seal-in diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada rangkaian praktis: start/stop dengan seal-in, interlock motor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam rangkaian praktis: start/stop dengan seal-in, interlock motor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam rangkaian praktis: start/stop dengan seal-in, interlock motor" sebagai bekal masuk; tanpa bekal itu, rangkaian praktis: start/stop dengan seal-in, interlock motor kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada rangkaian praktis: start/stop dengan seal-in, interlock motor untuk dipakai pada bab berikutnya, "Keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian konvensi penamaan tag dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung konvensi penamaan tag; Penerapan konvensi penamaan tag pada kasus nyata; Batas keabsahan dan kegagalan model konvensi penamaan tag. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian konvensi penamaan tag dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konvensi penamaan tag secara tepat dalam rangkaian keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai konvensi penamaan tag — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian konvensi penamaan tag dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konvensi penamaan tag, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — konvensi penamaan tag — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konvensi penamaan tag.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konvensi penamaan tag, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini yang memuat konvensi penamaan tag: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada konvensi penamaan tag baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konvensi penamaan tag diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konvensi penamaan tag, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung konvensi penamaan tag") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, konvensi penamaan tag meletakkan bekal bagi seluruh rangkaian keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung konvensi penamaan tag", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung konvensi penamaan tag</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konvensi penamaan tag secara tepat dalam rangkaian keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai konvensi penamaan tag — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung konvensi penamaan tag pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konvensi penamaan tag, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — konvensi penamaan tag — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konvensi penamaan tag.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konvensi penamaan tag, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini yang memuat konvensi penamaan tag: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada konvensi penamaan tag baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konvensi penamaan tag diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konvensi penamaan tag, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian konvensi penamaan tag dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan konvensi penamaan tag pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian konvensi penamaan tag dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, konvensi penamaan tag kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan konvensi penamaan tag pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan konvensi penamaan tag pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konvensi penamaan tag secara tepat dalam rangkaian keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan konvensi penamaan tag dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan konvensi penamaan tag pada kasus nyata dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konvensi penamaan tag sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — konvensi penamaan tag — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konvensi penamaan tag diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konvensi penamaan tag pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konvensi penamaan tag dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada konvensi penamaan tag, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konvensi penamaan tag yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konvensi penamaan tag dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung konvensi penamaan tag") dan subbab berikutnya ("Batas keabsahan dan kegagalan model konvensi penamaan tag") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung konvensi penamaan tag" sebagai bekal masuk; tanpa bekal itu, konvensi penamaan tag kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model konvensi penamaan tag", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konvensi penamaan tag sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada konvensi penamaan tag rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model konvensi penamaan tag</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konvensi penamaan tag secara tepat dalam rangkaian keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok konvensi penamaan tag tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model konvensi penamaan tag pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konvensi penamaan tag, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (konvensi penamaan tag) diurai lebih dulu, sebab kekeliruan pada keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konvensi penamaan tag.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konvensi penamaan tag, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini yang memuat konvensi penamaan tag: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada konvensi penamaan tag baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konvensi penamaan tag diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konvensi penamaan tag, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan konvensi penamaan tag pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai konvensi penamaan tag") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan konvensi penamaan tag pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, konvensi penamaan tag kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai konvensi penamaan tag", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai konvensi penamaan tag</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konvensi penamaan tag secara tepat dalam rangkaian keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan konvensi penamaan tag dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai konvensi penamaan tag dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: konvensi penamaan tag dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — konvensi penamaan tag — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada konvensi penamaan tag bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal konvensi penamaan tag dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini diambil kasus yang memuat konvensi penamaan tag, lalu konvensi penamaan tag dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data konvensi penamaan tag dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga konvensi penamaan tag harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model konvensi penamaan tag") dan subbab berikutnya ("Sejarah singkat pemahaman tentang konvensi penamaan tag") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model konvensi penamaan tag" sebagai bekal masuk; tanpa bekal itu, konvensi penamaan tag kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang konvensi penamaan tag", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada konvensi penamaan tag, kekeliruan khas pembaca adalah tertukar antara konvensi penamaan tag dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang konvensi penamaan tag</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konvensi penamaan tag secara tepat dalam rangkaian keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok konvensi penamaan tag tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang konvensi penamaan tag dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konvensi penamaan tag, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — konvensi penamaan tag — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konvensi penamaan tag.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konvensi penamaan tag, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini yang memuat konvensi penamaan tag: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada konvensi penamaan tag baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konvensi penamaan tag diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konvensi penamaan tag, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai konvensi penamaan tag") dan subbab berikutnya ("Sintesis sementara mengenai konvensi penamaan tag") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai konvensi penamaan tag" sebagai bekal masuk; tanpa bekal itu, konvensi penamaan tag kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai konvensi penamaan tag", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai konvensi penamaan tag</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konvensi penamaan tag secara tepat dalam rangkaian keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil konvensi penamaan tag dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai konvensi penamaan tag dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konvensi penamaan tag, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — konvensi penamaan tag — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konvensi penamaan tag.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konvensi penamaan tag, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini yang memuat konvensi penamaan tag: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada konvensi penamaan tag baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konvensi penamaan tag diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konvensi penamaan tag, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang konvensi penamaan tag") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang konvensi penamaan tag" sebagai bekal masuk; tanpa bekal itu, konvensi penamaan tag kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan konvensi penamaan tag dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD); Salah tafsir yang lazim mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD); Pertanyaan terbuka terkait timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan timer (TON dari counter (CTU dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian timer (TON dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (timer (TON; counter (CTU; CTUD)) diurai lebih dulu, sebab kekeliruan pada keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini diambil kasus yang memuat timer (TON, lalu timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data timer (TON dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) meletakkan bekal bagi seluruh rangkaian keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai timer (TON — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model timer (TON pada subbab ini</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — timer (TON; counter (CTU; CTUD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini yang memuat timer (TON: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada timer (TON diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan timer (TON dari counter (CTU dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai timer (TON dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — timer (TON; counter (CTU; CTUD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini diambil kasus yang memuat timer (TON, lalu timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data timer (TON dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") dan subbab berikutnya ("Pertanyaan terbuka terkait timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), kekeliruan khas pembaca adalah tertukar antara timer (TON dan counter (CTU, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok timer (TON tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait timer (TON dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — timer (TON; counter (CTU; CTUD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini yang memuat timer (TON: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada timer (TON diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok timer (TON tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang timer (TON dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — timer (TON; counter (CTU; CTUD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus timer (TON dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data timer (TON yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok timer (TON tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan timer (TON dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Unsur istilah yang menyusunnya (timer (TON; counter (CTU; CTUD)) diurai lebih dulu, sebab kekeliruan pada keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini yang memuat timer (TON: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada timer (TON diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok timer (TON tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam timer (TON dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — timer (TON; counter (CTU; CTUD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus timer (TON dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data timer (TON yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada konvensi penamaan tag". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Parameter penentu dan sensitivitasnya pada konvensi penamaan tag</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar konvensi penamaan tag; Mekanisme konvensi penamaan tag langkah demi langkah; Batas keabsahan dan kegagalan model konvensi penamaan tag; Sejarah singkat pemahaman tentang konvensi penamaan tag. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada konvensi penamaan tag sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar konvensi penamaan tag</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konvensi penamaan tag secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Pada akhir subbab, pembaca sanggup membedakan konvensi penamaan tag dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag</li>
    <li>Pokok hubungan dasar konvensi penamaan tag pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konvensi penamaan tag sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — konvensi penamaan tag — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada konvensi penamaan tag, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konvensi penamaan tag diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konvensi penamaan tag pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konvensi penamaan tag dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada konvensi penamaan tag, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konvensi penamaan tag yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konvensi penamaan tag dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Ruang subbab berikutnya ("Mekanisme konvensi penamaan tag langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, konvensi penamaan tag meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Ke depan, hasilnya diteruskan ke "Mekanisme konvensi penamaan tag langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konvensi penamaan tag sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada konvensi penamaan tag rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme konvensi penamaan tag langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konvensi penamaan tag secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Pada akhir subbab, pembaca sanggup membedakan konvensi penamaan tag dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme konvensi penamaan tag langkah demi langkah dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konvensi penamaan tag sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Unsur istilah yang menyusunnya (konvensi penamaan tag) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada konvensi penamaan tag umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konvensi penamaan tag diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konvensi penamaan tag pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konvensi penamaan tag dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada konvensi penamaan tag, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konvensi penamaan tag yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konvensi penamaan tag dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar konvensi penamaan tag") dan subbab berikutnya ("Batas keabsahan dan kegagalan model konvensi penamaan tag") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar konvensi penamaan tag" sebagai bekal masuk; tanpa bekal itu, konvensi penamaan tag kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model konvensi penamaan tag", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konvensi penamaan tag sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada konvensi penamaan tag rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model konvensi penamaan tag</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konvensi penamaan tag secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Pada akhir subbab, pembaca sanggup membedakan konvensi penamaan tag dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag</li>
    <li>Pokok kegagalan model konvensi penamaan tag pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah konvensi penamaan tag, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — konvensi penamaan tag — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks konvensi penamaan tag.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada konvensi penamaan tag, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada konvensi penamaan tag yang memuat konvensi penamaan tag: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada konvensi penamaan tag baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada konvensi penamaan tag diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada konvensi penamaan tag, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Ruang subbab sebelumnya ("Mekanisme konvensi penamaan tag langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang konvensi penamaan tag") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme konvensi penamaan tag langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, konvensi penamaan tag kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang konvensi penamaan tag", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang konvensi penamaan tag</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konvensi penamaan tag secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Pada akhir subbab, pembaca sanggup membedakan konvensi penamaan tag dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang konvensi penamaan tag dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konvensi penamaan tag sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — konvensi penamaan tag — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada konvensi penamaan tag, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konvensi penamaan tag diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konvensi penamaan tag pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konvensi penamaan tag dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada konvensi penamaan tag, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konvensi penamaan tag yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konvensi penamaan tag dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada konvensi penamaan tag dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model konvensi penamaan tag") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan konvensi penamaan tag") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model konvensi penamaan tag" sebagai bekal masuk; tanpa bekal itu, konvensi penamaan tag kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan konvensi penamaan tag", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konvensi penamaan tag sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan konvensi penamaan tag</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan konvensi penamaan tag secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil konvensi penamaan tag dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan konvensi penamaan tag dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti konvensi penamaan tag sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Istilah penyusunnya — konvensi penamaan tag — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur konvensi penamaan tag diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi konvensi penamaan tag pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus konvensi penamaan tag dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada konvensi penamaan tag, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data konvensi penamaan tag yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang konvensi penamaan tag dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang konvensi penamaan tag") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang konvensi penamaan tag" sebagai bekal masuk; tanpa bekal itu, konvensi penamaan tag kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada konvensi penamaan tag untuk dipakai pada bab berikutnya, "Keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil konvensi penamaan tag sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada konvensi penamaan tag rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada konvensi penamaan tag. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem interlock dan relai keselamatan terpisah dari logika proses biasa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui bukti, data, dan contoh pendukung master control relay dan interlock (saling kunci); Batas keabsahan dan kegagalan model master control relay dan interlock (saling kunci); Pertanyaan terbuka terkait master control relay dan interlock (saling kunci); Teknik pengukuran yang terkait dengan master control relay dan interlock (saling kunci). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung master control relay dan interlock (saling kunci)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan master control relay dan interlock (saling kunci) secara tepat dalam rangkaian keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil master control relay dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung master control relay pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti master control relay dan interlock (saling kunci) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (master control relay; interlock (saling kunci)) diurai lebih dulu, sebab kekeliruan pada keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur master control relay dan interlock (saling kunci) diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi master control relay dan interlock (saling kunci) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus master control relay dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada master control relay dan interlock (saling kunci), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data master control relay yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang master control relay dan interlock (saling kunci) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model master control relay dan interlock (saling kunci)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, master control relay dan interlock (saling kunci) meletakkan bekal bagi seluruh rangkaian keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model master control relay dan interlock (saling kunci)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil master control relay dan interlock (saling kunci) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model master control relay dan interlock (saling kunci)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan master control relay dan interlock (saling kunci) secara tepat dalam rangkaian keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok master control relay tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model master control relay pada subbab ini</li>
    <li>Pokok interlock (saling kunci) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti master control relay dan interlock (saling kunci) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — master control relay; interlock (saling kunci) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur master control relay dan interlock (saling kunci) diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi master control relay dan interlock (saling kunci) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus master control relay dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada master control relay dan interlock (saling kunci), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data master control relay yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang master control relay dan interlock (saling kunci) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung master control relay dan interlock (saling kunci)") dan subbab berikutnya ("Pertanyaan terbuka terkait master control relay dan interlock (saling kunci)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung master control relay dan interlock (saling kunci)" sebagai bekal masuk; tanpa bekal itu, master control relay dan interlock (saling kunci) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait master control relay dan interlock (saling kunci)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil master control relay dan interlock (saling kunci) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait master control relay dan interlock (saling kunci)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan master control relay dan interlock (saling kunci) secara tepat dalam rangkaian keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai master control relay — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait master control relay dalam keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini</li>
    <li>Pokok interlock (saling kunci) pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah master control relay dan interlock (saling kunci), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — master control relay; interlock (saling kunci) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks master control relay dan interlock (saling kunci).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada master control relay dan interlock (saling kunci), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini yang memuat master control relay: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada master control relay dan interlock (saling kunci) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada master control relay diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada master control relay dan interlock (saling kunci), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model master control relay dan interlock (saling kunci)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan master control relay dan interlock (saling kunci)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model master control relay dan interlock (saling kunci)" sebagai bekal masuk; tanpa bekal itu, master control relay dan interlock (saling kunci) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan master control relay dan interlock (saling kunci)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan master control relay dan interlock (saling kunci)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan master control relay dan interlock (saling kunci) secara tepat dalam rangkaian keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai master control relay — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan master control relay dalam keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini</li>
    <li>Pokok interlock (saling kunci) pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti master control relay dan interlock (saling kunci) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — master control relay; interlock (saling kunci) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur master control relay dan interlock (saling kunci) diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi master control relay dan interlock (saling kunci) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus master control relay dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada master control relay dan interlock (saling kunci), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data master control relay yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang master control relay dan interlock (saling kunci) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait master control relay dan interlock (saling kunci)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam master control relay dan interlock (saling kunci)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait master control relay dan interlock (saling kunci)" sebagai bekal masuk; tanpa bekal itu, master control relay dan interlock (saling kunci) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam master control relay dan interlock (saling kunci)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil master control relay dan interlock (saling kunci) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada master control relay dan interlock (saling kunci) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam master control relay dan interlock (saling kunci)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan master control relay dan interlock (saling kunci) secara tepat dalam rangkaian keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok master control relay tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam master control relay dalam keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini</li>
    <li>Pokok interlock (saling kunci) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: master control relay dan interlock (saling kunci) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — master control relay; interlock (saling kunci) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada master control relay dan interlock (saling kunci) bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal master control relay dan interlock (saling kunci) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini diambil kasus yang memuat master control relay, lalu master control relay dan interlock (saling kunci) dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data master control relay dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga master control relay dan interlock (saling kunci) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan master control relay dan interlock (saling kunci)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan master control relay dan interlock (saling kunci)" sebagai bekal masuk; tanpa bekal itu, master control relay dan interlock (saling kunci) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan master control relay dan interlock (saling kunci) dengan bahasan lain di buku ini dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD); Bukti, data, dan contoh pendukung timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD); Penerapan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada kasus nyata; Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai timer (TON — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok hubungan dasar timer (TON pada subbab ini</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — timer (TON; counter (CTU; CTUD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diambil kasus yang memuat timer (TON, lalu timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data timer (TON dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), kekeliruan khas pembaca adalah tertukar antara timer (TON dan counter (CTU, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok timer (TON tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung timer (TON pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — timer (TON; counter (CTU; CTUD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus timer (TON dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data timer (TON yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") dan subbab berikutnya ("Penerapan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Pada akhir subbab, pembaca sanggup membedakan timer (TON dari counter (CTU dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan timer (TON dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — timer (TON; counter (CTU; CTUD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus timer (TON dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data timer (TON yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok timer (TON tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok kegagalan model timer (TON pada subbab ini</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — timer (TON; counter (CTU; CTUD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus timer (TON dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data timer (TON yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Ruang subbab sebelumnya ("Penerapan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil timer (TON dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan timer (TON dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Unsur istilah yang menyusunnya (timer (TON; counter (CTU; CTUD)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diambil kasus yang memuat timer (TON, lalu timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data timer (TON dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), kekeliruan khas pembaca adalah tertukar antara timer (TON dan counter (CTU, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok timer (TON tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam timer (TON dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (timer (TON; counter (CTU; CTUD)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) diambil kasus yang memuat timer (TON, lalu timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data timer (TON dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") dan subbab berikutnya ("Sintesis sementara mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) secara tepat dalam rangkaian pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Pada akhir subbab, pembaca sanggup membedakan timer (TON dari counter (CTU dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai timer (TON dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)</li>
    <li>Pokok counter (CTU pada subbab ini</li>
    <li>Pokok CTUD) pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — timer (TON; counter (CTU; CTUD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) yang memuat timer (TON: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada timer (TON diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD)" sebagai bekal masuk; tanpa bekal itu, timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar timer (TON, TOF, TP) dan counter (CTU, CTD, CTUD) untuk dipakai pada bab berikutnya, "Studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar master control relay dan interlock (saling kunci); Penerapan master control relay dan interlock (saling kunci) pada kasus nyata; Batas keabsahan dan kegagalan model master control relay dan interlock (saling kunci); Salah tafsir yang lazim mengenai master control relay dan interlock (saling kunci). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar master control relay dan interlock (saling kunci)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan master control relay dan interlock (saling kunci) secara tepat dalam rangkaian studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan master control relay dari interlock (saling kunci) dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata</li>
    <li>Pokok hubungan dasar master control relay pada subbab ini</li>
    <li>Pokok interlock (saling kunci) pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah master control relay dan interlock (saling kunci), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — master control relay; interlock (saling kunci) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks master control relay dan interlock (saling kunci).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada master control relay dan interlock (saling kunci), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata yang memuat master control relay: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada master control relay dan interlock (saling kunci) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada master control relay diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada master control relay dan interlock (saling kunci), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Ruang subbab berikutnya ("Penerapan master control relay dan interlock (saling kunci) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, master control relay dan interlock (saling kunci) meletakkan bekal bagi seluruh rangkaian studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan master control relay dan interlock (saling kunci) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada master control relay dan interlock (saling kunci) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (interlock dan relai keselamatan terpisah dari logika proses biasa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan master control relay dan interlock (saling kunci) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan master control relay dan interlock (saling kunci) secara tepat dalam rangkaian studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai master control relay — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan master control relay dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata</li>
    <li>Pokok interlock (saling kunci) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: master control relay dan interlock (saling kunci) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — master control relay; interlock (saling kunci) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada master control relay dan interlock (saling kunci) bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal master control relay dan interlock (saling kunci) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata diambil kasus yang memuat master control relay, lalu master control relay dan interlock (saling kunci) dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data master control relay dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga master control relay dan interlock (saling kunci) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar master control relay dan interlock (saling kunci)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model master control relay dan interlock (saling kunci)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar master control relay dan interlock (saling kunci)" sebagai bekal masuk; tanpa bekal itu, master control relay dan interlock (saling kunci) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model master control relay dan interlock (saling kunci)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada master control relay dan interlock (saling kunci), kekeliruan khas pembaca adalah tertukar antara master control relay dan interlock (saling kunci), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model master control relay dan interlock (saling kunci)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan master control relay dan interlock (saling kunci) secara tepat dalam rangkaian studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok master control relay tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata</li>
    <li>Pokok kegagalan model master control relay pada subbab ini</li>
    <li>Pokok interlock (saling kunci) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: master control relay dan interlock (saling kunci) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — master control relay; interlock (saling kunci) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada master control relay dan interlock (saling kunci) bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal master control relay dan interlock (saling kunci) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata diambil kasus yang memuat master control relay, lalu master control relay dan interlock (saling kunci) dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data master control relay dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga master control relay dan interlock (saling kunci) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan master control relay dan interlock (saling kunci) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai master control relay dan interlock (saling kunci)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan master control relay dan interlock (saling kunci) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, master control relay dan interlock (saling kunci) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai master control relay dan interlock (saling kunci)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai master control relay dan interlock (saling kunci)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan master control relay dan interlock (saling kunci) secara tepat dalam rangkaian studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil master control relay dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai master control relay dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata</li>
    <li>Pokok interlock (saling kunci) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti master control relay dan interlock (saling kunci) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — master control relay; interlock (saling kunci) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur master control relay dan interlock (saling kunci) diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi master control relay dan interlock (saling kunci) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus master control relay dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada master control relay dan interlock (saling kunci), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data master control relay yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang master control relay dan interlock (saling kunci) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model master control relay dan interlock (saling kunci)") dan subbab berikutnya ("Pertanyaan terbuka terkait master control relay dan interlock (saling kunci)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model master control relay dan interlock (saling kunci)" sebagai bekal masuk; tanpa bekal itu, master control relay dan interlock (saling kunci) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait master control relay dan interlock (saling kunci)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil master control relay dan interlock (saling kunci) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada master control relay dan interlock (saling kunci) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem interlock dan relai keselamatan terpisah dari logika proses biasa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait master control relay dan interlock (saling kunci)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan master control relay dan interlock (saling kunci) secara tepat dalam rangkaian studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok master control relay tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait master control relay dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata</li>
    <li>Pokok interlock (saling kunci) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah master control relay dan interlock (saling kunci), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — master control relay; interlock (saling kunci) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks master control relay dan interlock (saling kunci).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada master control relay dan interlock (saling kunci), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata yang memuat master control relay: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada master control relay dan interlock (saling kunci) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada master control relay diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada master control relay dan interlock (saling kunci), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai master control relay dan interlock (saling kunci)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai master control relay dan interlock (saling kunci)" sebagai bekal masuk; tanpa bekal itu, master control relay dan interlock (saling kunci) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: master control relay dan interlock (saling kunci) pada sistem nyata untuk dipakai pada bab berikutnya, "Studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013; Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013; Sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata diambil kasus yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 meletakkan bekal bagi seluruh rangkaian studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata</li>
    <li>Pokok kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata diambil kasus yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Ruang subbab sebelumnya ("Pengertian bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bahasa ladder diagram (LD) sesuai IEC 61131-3:2013.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata yang memuat bahasa ladder diagram (LD) sesuai IEC 61131-3:2013: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") dan subbab berikutnya ("Sintesis sementara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 secara tepat dalam rangkaian studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada bahasa ladder diagram (LD) sesuai IEC 61131-3:2013, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang bahasa ladder diagram (LD) sesuai IEC 61131-3:2013" sebagai bekal masuk; tanpa bekal itu, bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 pada sistem nyata untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bahasa ladder diagram (LD) sesuai IEC 61131-3:2013 sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Tangga yang Hidup: Ladder Diagram dan Interlock Dasar" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok PLC, SCADA, dan Otomasi Pabrik. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: tangga yang Hidup: Ladder Diagram dan Interlock Dasar dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
