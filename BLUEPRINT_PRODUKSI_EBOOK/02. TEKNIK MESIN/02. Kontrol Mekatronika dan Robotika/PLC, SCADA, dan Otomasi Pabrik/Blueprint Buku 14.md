<h1>Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> Arsitektur PLC: CPU dan memori (program, data), unit I/O digital (DI/DO) dan analog (AI/AO), power supply, rak (rack/backplane), modul komunikasi; siklus pemindaian (scan cycle: baca input → eksekusi program → tulis output) dan implikasinya terhadap waktu respons; sistem pengalamatan I/O; PLC kompak versus modular; kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol); instalasi panel dan wiring dasar. TIDAK membahas pemrograman (milik Buku 15 (Kontrol Mekatronika dan Robotika) dst.), tidak membahas sensor dan aktuator secara detail (milik rumpun Sensor dan Aktuator), dan tidak membahas desain panel listrik lengkap (milik cabang Teknik Produksi dan Manufaktur — di luar cakupan seri ini)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar PLC kompak versus modular". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pertanyaan terbuka seputar PLC kompak versus modular</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian PLC kompak versus modular dan kedudukannya dalam bab ini; Mekanisme PLC kompak versus modular langkah demi langkah; Penerapan PLC kompak versus modular pada kasus nyata; Pertanyaan terbuka terkait PLC kompak versus modular. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar PLC kompak versus modular sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PLC kompak versus modular dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian pertanyaan terbuka seputar PLC kompak versus modular. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC kompak versus modular dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PLC kompak versus modular dalam pertanyaan terbuka seputar PLC kompak versus modular</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC kompak versus modular sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — PLC kompak versus modular — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar PLC kompak versus modular. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC kompak versus modular diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC kompak versus modular pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC kompak versus modular dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada PLC kompak versus modular, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC kompak versus modular yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC kompak versus modular dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar PLC kompak versus modular dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme PLC kompak versus modular langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PLC kompak versus modular meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar PLC kompak versus modular. Ke depan, hasilnya diteruskan ke "Mekanisme PLC kompak versus modular langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC kompak versus modular sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme PLC kompak versus modular langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian pertanyaan terbuka seputar PLC kompak versus modular. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC kompak versus modular — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PLC kompak versus modular langkah demi langkah dalam pertanyaan terbuka seputar PLC kompak versus modular</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC kompak versus modular sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (PLC kompak versus modular) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar PLC kompak versus modular umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC kompak versus modular diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC kompak versus modular pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC kompak versus modular dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada PLC kompak versus modular, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC kompak versus modular yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC kompak versus modular dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar PLC kompak versus modular. Ruang subbab sebelumnya ("Pengertian PLC kompak versus modular dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan PLC kompak versus modular pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PLC kompak versus modular dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan PLC kompak versus modular pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC kompak versus modular sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PLC kompak versus modular rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar PLC kompak versus modular. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan PLC kompak versus modular pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian pertanyaan terbuka seputar PLC kompak versus modular. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC kompak versus modular dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PLC kompak versus modular pada kasus nyata dalam pertanyaan terbuka seputar PLC kompak versus modular</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC kompak versus modular sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Istilah penyusunnya — PLC kompak versus modular — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar PLC kompak versus modular. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC kompak versus modular diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC kompak versus modular pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC kompak versus modular dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada PLC kompak versus modular, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC kompak versus modular yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC kompak versus modular dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar PLC kompak versus modular. Ruang subbab sebelumnya ("Mekanisme PLC kompak versus modular langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait PLC kompak versus modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PLC kompak versus modular langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PLC kompak versus modular", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC kompak versus modular sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PLC kompak versus modular rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar PLC kompak versus modular. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait PLC kompak versus modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian pertanyaan terbuka seputar PLC kompak versus modular. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC kompak versus modular tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PLC kompak versus modular dalam pertanyaan terbuka seputar PLC kompak versus modular</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC kompak versus modular sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — PLC kompak versus modular — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar PLC kompak versus modular, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC kompak versus modular diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC kompak versus modular pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC kompak versus modular dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada PLC kompak versus modular, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC kompak versus modular yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC kompak versus modular dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar PLC kompak versus modular. Ruang subbab sebelumnya ("Penerapan PLC kompak versus modular pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PLC kompak versus modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PLC kompak versus modular pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PLC kompak versus modular", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC kompak versus modular sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan PLC kompak versus modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian pertanyaan terbuka seputar PLC kompak versus modular. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC kompak versus modular — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PLC kompak versus modular dalam pertanyaan terbuka seputar PLC kompak versus modular</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PLC kompak versus modular dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — PLC kompak versus modular — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar PLC kompak versus modular. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PLC kompak versus modular bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PLC kompak versus modular dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar PLC kompak versus modular diambil kasus yang memuat PLC kompak versus modular, lalu PLC kompak versus modular dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PLC kompak versus modular dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PLC kompak versus modular harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar PLC kompak versus modular dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PLC kompak versus modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PLC kompak versus modular" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar PLC kompak versus modular untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar PLC kompak versus modular dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PLC kompak versus modular, kekeliruan khas pembaca adalah tertukar antara PLC kompak versus modular dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui bukti, data, dan contoh pendukung instalasi panel dan wiring dasar; Penerapan instalasi panel dan wiring dasar pada kasus nyata; Batas keabsahan dan kegagalan model instalasi panel dan wiring dasar; Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar. Pada akhir subbab, pembaca sanggup membedakan instalasi panel dari wiring dasar dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung instalasi panel pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: instalasi panel dan wiring dasar dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — instalasi panel; wiring dasar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada instalasi panel dan wiring dasar bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal instalasi panel dan wiring dasar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar diambil kasus yang memuat instalasi panel, lalu instalasi panel dan wiring dasar dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data instalasi panel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga instalasi panel dan wiring dasar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar. Ruang subbab berikutnya ("Penerapan instalasi panel dan wiring dasar pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, instalasi panel dan wiring dasar meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar. Ke depan, hasilnya diteruskan ke "Penerapan instalasi panel dan wiring dasar pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan instalasi panel dan wiring dasar pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instalasi panel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan instalasi panel dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar</li>
    <li>Pokok wiring dasar pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: instalasi panel dan wiring dasar dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Istilah penyusunnya — instalasi panel; wiring dasar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada instalasi panel dan wiring dasar bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal instalasi panel dan wiring dasar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar diambil kasus yang memuat instalasi panel, lalu instalasi panel dan wiring dasar dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data instalasi panel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga instalasi panel dan wiring dasar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung instalasi panel dan wiring dasar") dan subbab berikutnya ("Batas keabsahan dan kegagalan model instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung instalasi panel dan wiring dasar" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model instalasi panel dan wiring dasar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada instalasi panel dan wiring dasar, kekeliruan khas pembaca adalah tertukar antara instalasi panel dan wiring dasar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil instalasi panel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar</li>
    <li>Pokok kegagalan model instalasi panel pada subbab ini</li>
    <li>Pokok wiring dasar pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instalasi panel dan wiring dasar sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (instalasi panel; wiring dasar) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instalasi panel dan wiring dasar diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instalasi panel dan wiring dasar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instalasi panel dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada instalasi panel dan wiring dasar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instalasi panel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instalasi panel dan wiring dasar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan instalasi panel dan wiring dasar pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan instalasi panel dan wiring dasar pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instalasi panel dan wiring dasar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instalasi panel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai instalasi panel dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar</li>
    <li>Pokok wiring dasar pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: instalasi panel dan wiring dasar dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — instalasi panel; wiring dasar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada instalasi panel dan wiring dasar bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal instalasi panel dan wiring dasar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar diambil kasus yang memuat instalasi panel, lalu instalasi panel dan wiring dasar dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data instalasi panel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga instalasi panel dan wiring dasar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model instalasi panel dan wiring dasar") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model instalasi panel dan wiring dasar" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan instalasi panel dan wiring dasar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada instalasi panel dan wiring dasar, kekeliruan khas pembaca adalah tertukar antara instalasi panel dan wiring dasar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil instalasi panel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan instalasi panel dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar</li>
    <li>Pokok wiring dasar pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instalasi panel dan wiring dasar sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — instalasi panel; wiring dasar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instalasi panel dan wiring dasar diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instalasi panel dan wiring dasar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instalasi panel dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada instalasi panel dan wiring dasar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instalasi panel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instalasi panel dan wiring dasar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam instalasi panel dan wiring dasar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instalasi panel dan wiring dasar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada instalasi panel dan wiring dasar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem siklus scan PLC: baca input, eksekusi logika, tulis output, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar. Pada akhir subbab, pembaca sanggup membedakan instalasi panel dari wiring dasar dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam instalasi panel dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar</li>
    <li>Pokok wiring dasar pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instalasi panel dan wiring dasar sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Unsur istilah yang menyusunnya (instalasi panel; wiring dasar) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instalasi panel dan wiring dasar diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instalasi panel dan wiring dasar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instalasi panel dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada instalasi panel dan wiring dasar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instalasi panel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instalasi panel dan wiring dasar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan instalasi panel dan wiring dasar" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang instalasi panel dan wiring dasar untuk dipakai pada bab berikutnya, "Model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instalasi panel dan wiring dasar sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program →; Mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah; Bukti, data, dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Pada akhir subbab, pembaca sanggup membedakan siklus pemindaian (scan cycle: baca input → eksekusi program → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: siklus pemindaian (scan cycle: baca input → eksekusi program → dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — siklus pemindaian (scan cycle: baca input → eksekusi program → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada siklus pemindaian (scan cycle: baca input → eksekusi program → bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal siklus pemindaian (scan cycle: baca input → eksekusi program → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → diambil kasus yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu siklus pemindaian (scan cycle: baca input → eksekusi program → dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data siklus pemindaian (scan cycle: baca input → eksekusi program → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga siklus pemindaian (scan cycle: baca input → eksekusi program → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, siklus pemindaian (scan cycle: baca input → eksekusi program → meletakkan bekal bagi seluruh rangkaian model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil siklus pemindaian (scan cycle: baca input → eksekusi program → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Pokok hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program → pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: siklus pemindaian (scan cycle: baca input → eksekusi program → dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (siklus pemindaian (scan cycle: baca input → eksekusi program →) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada siklus pemindaian (scan cycle: baca input → eksekusi program → bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal siklus pemindaian (scan cycle: baca input → eksekusi program → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → diambil kasus yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu siklus pemindaian (scan cycle: baca input → eksekusi program → dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data siklus pemindaian (scan cycle: baca input → eksekusi program → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga siklus pemindaian (scan cycle: baca input → eksekusi program → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab sebelumnya ("Pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada siklus pemindaian (scan cycle: baca input → eksekusi program →, kekeliruan khas pembaca adalah tertukar antara siklus pemindaian (scan cycle: baca input → eksekusi program → dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Pada akhir subbab, pembaca sanggup membedakan siklus pemindaian (scan cycle: baca input → eksekusi program → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti siklus pemindaian (scan cycle: baca input → eksekusi program → sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — siklus pemindaian (scan cycle: baca input → eksekusi program → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur siklus pemindaian (scan cycle: baca input → eksekusi program → diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi siklus pemindaian (scan cycle: baca input → eksekusi program → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus siklus pemindaian (scan cycle: baca input → eksekusi program → dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada siklus pemindaian (scan cycle: baca input → eksekusi program →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data siklus pemindaian (scan cycle: baca input → eksekusi program → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang siklus pemindaian (scan cycle: baca input → eksekusi program → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program →") dan subbab berikutnya ("Bukti, data, dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program →" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil siklus pemindaian (scan cycle: baca input → eksekusi program → sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada siklus pemindaian (scan cycle: baca input → eksekusi program → rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Pada akhir subbab, pembaca sanggup membedakan siklus pemindaian (scan cycle: baca input → eksekusi program → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program → pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah siklus pemindaian (scan cycle: baca input → eksekusi program →, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — siklus pemindaian (scan cycle: baca input → eksekusi program → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks siklus pemindaian (scan cycle: baca input → eksekusi program →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada siklus pemindaian (scan cycle: baca input → eksekusi program →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada siklus pemindaian (scan cycle: baca input → eksekusi program → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada siklus pemindaian (scan cycle: baca input → eksekusi program → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab sebelumnya ("Mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok siklus pemindaian (scan cycle: baca input → eksekusi program → tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai siklus pemindaian (scan cycle: baca input → eksekusi program → dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah siklus pemindaian (scan cycle: baca input → eksekusi program →, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (siklus pemindaian (scan cycle: baca input → eksekusi program →) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks siklus pemindaian (scan cycle: baca input → eksekusi program →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada siklus pemindaian (scan cycle: baca input → eksekusi program →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada siklus pemindaian (scan cycle: baca input → eksekusi program → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada siklus pemindaian (scan cycle: baca input → eksekusi program → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program →") dan subbab berikutnya ("Sejarah singkat pemahaman tentang siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program →" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada siklus pemindaian (scan cycle: baca input → eksekusi program → ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai siklus pemindaian (scan cycle: baca input → eksekusi program → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang siklus pemindaian (scan cycle: baca input → eksekusi program → dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: siklus pemindaian (scan cycle: baca input → eksekusi program → dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — siklus pemindaian (scan cycle: baca input → eksekusi program → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada siklus pemindaian (scan cycle: baca input → eksekusi program → bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal siklus pemindaian (scan cycle: baca input → eksekusi program → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → diambil kasus yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu siklus pemindaian (scan cycle: baca input → eksekusi program → dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data siklus pemindaian (scan cycle: baca input → eksekusi program → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga siklus pemindaian (scan cycle: baca input → eksekusi program → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai siklus pemindaian (scan cycle: baca input → eksekusi program →") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai siklus pemindaian (scan cycle: baca input → eksekusi program →" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai siklus pemindaian (scan cycle: baca input → eksekusi program → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan siklus pemindaian (scan cycle: baca input → eksekusi program → dalam model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: siklus pemindaian (scan cycle: baca input → eksekusi program → dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — siklus pemindaian (scan cycle: baca input → eksekusi program → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada siklus pemindaian (scan cycle: baca input → eksekusi program → bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal siklus pemindaian (scan cycle: baca input → eksekusi program → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → diambil kasus yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu siklus pemindaian (scan cycle: baca input → eksekusi program → dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data siklus pemindaian (scan cycle: baca input → eksekusi program → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga siklus pemindaian (scan cycle: baca input → eksekusi program → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang siklus pemindaian (scan cycle: baca input → eksekusi program →" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk siklus pemindaian (scan cycle: baca input → eksekusi program → dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada siklus pemindaian (scan cycle: baca input → eksekusi program →, kekeliruan khas pembaca adalah tertukar antara siklus pemindaian (scan cycle: baca input → eksekusi program → dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata; Salah tafsir yang lazim mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O; Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O; Sejarah singkat pemahaman tentang arsitektur PLC: CPU dan memori (program, data), unit I/O. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Pada akhir subbab, pembaca sanggup membedakan arsitektur PLC: CPU dari memori (program dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan arsitektur PLC: CPU dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (arsitektur PLC: CPU; memori (program; data)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, arsitektur PLC: CPU dan memori (program, data), unit I/O meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada arsitektur PLC: CPU dan memori (program, data), unit I/O rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arsitektur PLC: CPU — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai arsitektur PLC: CPU dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arsitektur PLC: CPU dan memori (program, data), unit I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — arsitektur PLC: CPU; memori (program; data) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O yang memuat arsitektur PLC: CPU: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada arsitektur PLC: CPU dan memori (program, data), unit I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arsitektur PLC: CPU diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada arsitektur PLC: CPU dan memori (program, data), unit I/O ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arsitektur PLC: CPU — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait arsitektur PLC: CPU dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arsitektur PLC: CPU dan memori (program, data), unit I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (arsitektur PLC: CPU; memori (program; data)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O yang memuat arsitektur PLC: CPU: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada arsitektur PLC: CPU dan memori (program, data), unit I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arsitektur PLC: CPU diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O") dan subbab berikutnya ("Sejarah singkat pemahaman tentang arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arsitektur PLC: CPU tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang arsitektur PLC: CPU dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arsitektur PLC: CPU dan memori (program, data), unit I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (arsitektur PLC: CPU; memori (program; data)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arsitektur PLC: CPU dan memori (program, data), unit I/O bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arsitektur PLC: CPU dan memori (program, data), unit I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O diambil kasus yang memuat arsitektur PLC: CPU, lalu arsitektur PLC: CPU dan memori (program, data), unit I/O dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arsitektur PLC: CPU dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arsitektur PLC: CPU dan memori (program, data), unit I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arsitektur PLC: CPU — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan arsitektur PLC: CPU dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — arsitektur PLC: CPU; memori (program; data) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O untuk dipakai pada bab berikutnya, "Bukti dan data mengenai PLC kompak versus modular". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada arsitektur PLC: CPU dan memori (program, data), unit I/O rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Bukti dan data mengenai PLC kompak versus modular</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar PLC kompak versus modular; Mekanisme PLC kompak versus modular langkah demi langkah; Penerapan PLC kompak versus modular pada kasus nyata; Batas keabsahan dan kegagalan model PLC kompak versus modular. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai PLC kompak versus modular sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar PLC kompak versus modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian bukti dan data mengenai PLC kompak versus modular. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC kompak versus modular tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai PLC kompak versus modular</li>
    <li>Pokok hubungan dasar PLC kompak versus modular pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC kompak versus modular, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — PLC kompak versus modular — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai PLC kompak versus modular. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC kompak versus modular.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC kompak versus modular, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai PLC kompak versus modular yang memuat PLC kompak versus modular: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada PLC kompak versus modular baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC kompak versus modular diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC kompak versus modular, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai PLC kompak versus modular. Ruang subbab berikutnya ("Mekanisme PLC kompak versus modular langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PLC kompak versus modular meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai PLC kompak versus modular. Ke depan, hasilnya diteruskan ke "Mekanisme PLC kompak versus modular langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PLC kompak versus modular ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme PLC kompak versus modular langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian bukti dan data mengenai PLC kompak versus modular. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC kompak versus modular dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PLC kompak versus modular langkah demi langkah dalam bukti dan data mengenai PLC kompak versus modular</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC kompak versus modular sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — PLC kompak versus modular — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai PLC kompak versus modular. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC kompak versus modular diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC kompak versus modular pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC kompak versus modular dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada PLC kompak versus modular, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC kompak versus modular yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC kompak versus modular dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai PLC kompak versus modular dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PLC kompak versus modular") dan subbab berikutnya ("Penerapan PLC kompak versus modular pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PLC kompak versus modular" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan PLC kompak versus modular pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC kompak versus modular sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PLC kompak versus modular rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai PLC kompak versus modular. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan PLC kompak versus modular pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian bukti dan data mengenai PLC kompak versus modular. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC kompak versus modular dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PLC kompak versus modular pada kasus nyata dalam bukti dan data mengenai PLC kompak versus modular</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC kompak versus modular, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — PLC kompak versus modular — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai PLC kompak versus modular, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC kompak versus modular.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC kompak versus modular, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai PLC kompak versus modular yang memuat PLC kompak versus modular: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada PLC kompak versus modular baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC kompak versus modular diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC kompak versus modular, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai PLC kompak versus modular. Ruang subbab sebelumnya ("Mekanisme PLC kompak versus modular langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PLC kompak versus modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PLC kompak versus modular langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PLC kompak versus modular", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PLC kompak versus modular ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model PLC kompak versus modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian bukti dan data mengenai PLC kompak versus modular. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC kompak versus modular tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai PLC kompak versus modular</li>
    <li>Pokok kegagalan model PLC kompak versus modular pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC kompak versus modular sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — PLC kompak versus modular — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai PLC kompak versus modular. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC kompak versus modular diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC kompak versus modular pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC kompak versus modular dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada PLC kompak versus modular, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC kompak versus modular yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC kompak versus modular dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai PLC kompak versus modular dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan PLC kompak versus modular pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PLC kompak versus modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PLC kompak versus modular pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PLC kompak versus modular", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC kompak versus modular sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai PLC kompak versus modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian bukti dan data mengenai PLC kompak versus modular. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC kompak versus modular — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PLC kompak versus modular dalam bukti dan data mengenai PLC kompak versus modular</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PLC kompak versus modular sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — PLC kompak versus modular — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai PLC kompak versus modular, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PLC kompak versus modular diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PLC kompak versus modular pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PLC kompak versus modular dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada PLC kompak versus modular, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PLC kompak versus modular yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PLC kompak versus modular dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai PLC kompak versus modular. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PLC kompak versus modular") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PLC kompak versus modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PLC kompak versus modular" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PLC kompak versus modular", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PLC kompak versus modular sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PLC kompak versus modular rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai PLC kompak versus modular. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam PLC kompak versus modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian bukti dan data mengenai PLC kompak versus modular. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC kompak versus modular tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PLC kompak versus modular dalam bukti dan data mengenai PLC kompak versus modular</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PLC kompak versus modular dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (PLC kompak versus modular) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai PLC kompak versus modular umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PLC kompak versus modular bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PLC kompak versus modular dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai PLC kompak versus modular diambil kasus yang memuat PLC kompak versus modular, lalu PLC kompak versus modular dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PLC kompak versus modular dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PLC kompak versus modular harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai PLC kompak versus modular dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PLC kompak versus modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PLC kompak versus modular" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai PLC kompak versus modular untuk dipakai pada bab berikutnya, "Keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai PLC kompak versus modular dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian arsitektur PLC: CPU dan memori (program, data), unit I/O dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O; Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O; Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian arsitektur PLC: CPU dan memori (program, data), unit I/O dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arsitektur PLC: CPU — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian arsitektur PLC: CPU dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (arsitektur PLC: CPU; memori (program; data)) diurai lebih dulu, sebab kekeliruan pada keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, arsitektur PLC: CPU dan memori (program, data), unit I/O meletakkan bekal bagi seluruh rangkaian keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arsitektur PLC: CPU dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar arsitektur PLC: CPU pada subbab ini</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arsitektur PLC: CPU dan memori (program, data), unit I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (arsitektur PLC: CPU; memori (program; data)) diurai lebih dulu, sebab kekeliruan pada keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini yang memuat arsitektur PLC: CPU: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada arsitektur PLC: CPU dan memori (program, data), unit I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arsitektur PLC: CPU diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian arsitektur PLC: CPU dan memori (program, data), unit I/O dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian arsitektur PLC: CPU dan memori (program, data), unit I/O dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada arsitektur PLC: CPU dan memori (program, data), unit I/O ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan arsitektur PLC: CPU dari memori (program dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung arsitektur PLC: CPU pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (arsitektur PLC: CPU; memori (program; data)) diurai lebih dulu, sebab kekeliruan pada keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O") dan subbab berikutnya ("Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan arsitektur PLC: CPU dari memori (program dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan arsitektur PLC: CPU dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — arsitektur PLC: CPU; memori (program; data) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada arsitektur PLC: CPU dan memori (program, data), unit I/O rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arsitektur PLC: CPU — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan arsitektur PLC: CPU dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — arsitektur PLC: CPU; memori (program; data) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada arsitektur PLC: CPU dan memori (program, data), unit I/O rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan arsitektur PLC: CPU dan memori (program, data), unit I/O dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O; Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O; Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata; Batas keabsahan dan kegagalan model arsitektur PLC: CPU dan memori (program, data), unit I/O. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arsitektur PLC: CPU dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok hubungan dasar arsitektur PLC: CPU pada subbab ini</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — arsitektur PLC: CPU; memori (program; data) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, arsitektur PLC: CPU dan memori (program, data), unit I/O meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada arsitektur PLC: CPU dan memori (program, data), unit I/O rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arsitektur PLC: CPU — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung arsitektur PLC: CPU pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arsitektur PLC: CPU dan memori (program, data), unit I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — arsitektur PLC: CPU; memori (program; data) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O yang memuat arsitektur PLC: CPU: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada arsitektur PLC: CPU dan memori (program, data), unit I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arsitektur PLC: CPU diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O") dan subbab berikutnya ("Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arsitektur PLC: CPU dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan arsitektur PLC: CPU dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arsitektur PLC: CPU dan memori (program, data), unit I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (arsitektur PLC: CPU; memori (program; data)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arsitektur PLC: CPU dan memori (program, data), unit I/O bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arsitektur PLC: CPU dan memori (program, data), unit I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O diambil kasus yang memuat arsitektur PLC: CPU, lalu arsitektur PLC: CPU dan memori (program, data), unit I/O dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arsitektur PLC: CPU dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arsitektur PLC: CPU dan memori (program, data), unit I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O") dan subbab berikutnya ("Batas keabsahan dan kegagalan model arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada arsitektur PLC: CPU dan memori (program, data), unit I/O, kekeliruan khas pembaca adalah tertukar antara arsitektur PLC: CPU dan memori (program, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arsitektur PLC: CPU tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok kegagalan model arsitektur PLC: CPU pada subbab ini</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arsitektur PLC: CPU dan memori (program, data), unit I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — arsitektur PLC: CPU; memori (program; data) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O yang memuat arsitektur PLC: CPU: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada arsitektur PLC: CPU dan memori (program, data), unit I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arsitektur PLC: CPU diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arsitektur PLC: CPU — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait arsitektur PLC: CPU dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arsitektur PLC: CPU dan memori (program, data), unit I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — arsitektur PLC: CPU; memori (program; data) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arsitektur PLC: CPU dan memori (program, data), unit I/O bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arsitektur PLC: CPU dan memori (program, data), unit I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O diambil kasus yang memuat arsitektur PLC: CPU, lalu arsitektur PLC: CPU dan memori (program, data), unit I/O dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arsitektur PLC: CPU dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arsitektur PLC: CPU dan memori (program, data), unit I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model arsitektur PLC: CPU dan memori (program, data), unit I/O") dan subbab berikutnya ("Sejarah singkat pemahaman tentang arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Pada akhir subbab, pembaca sanggup membedakan arsitektur PLC: CPU dari memori (program dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang arsitektur PLC: CPU dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arsitektur PLC: CPU dan memori (program, data), unit I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — arsitektur PLC: CPU; memori (program; data) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O yang memuat arsitektur PLC: CPU: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada arsitektur PLC: CPU dan memori (program, data), unit I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arsitektur PLC: CPU diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arsitektur PLC: CPU tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan arsitektur PLC: CPU dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arsitektur PLC: CPU dan memori (program, data), unit I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (arsitektur PLC: CPU; memori (program; data)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O yang memuat arsitektur PLC: CPU: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada arsitektur PLC: CPU dan memori (program, data), unit I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arsitektur PLC: CPU diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada arsitektur PLC: CPU dan memori (program, data), unit I/O untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada arsitektur PLC: CPU dan memori (program, data), unit I/O ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (HMI menampilkan proses dan alarm; historian menyimpan data historis); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sistem pengalamatan I/O; Penerapan sistem pengalamatan I/O pada kasus nyata; Batas keabsahan dan kegagalan model sistem pengalamatan I/O. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sistem pengalamatan I/O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sistem pengalamatan I/O dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem pengalamatan I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem pengalamatan I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem pengalamatan I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O yang memuat sistem pengalamatan I/O: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada sistem pengalamatan I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem pengalamatan I/O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem pengalamatan I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sistem pengalamatan I/O meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Pada akhir subbab, pembaca sanggup membedakan sistem pengalamatan I/O dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O</li>
    <li>Pokok hubungan dasar sistem pengalamatan I/O pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem pengalamatan I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem pengalamatan I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem pengalamatan I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O yang memuat sistem pengalamatan I/O: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada sistem pengalamatan I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem pengalamatan I/O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem pengalamatan I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sistem pengalamatan I/O pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sistem pengalamatan I/O pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sistem pengalamatan I/O ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (interlock dan relai keselamatan terpisah dari logika proses biasa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sistem pengalamatan I/O pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem pengalamatan I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sistem pengalamatan I/O pada kasus nyata dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sistem pengalamatan I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — sistem pengalamatan I/O — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sistem pengalamatan I/O diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sistem pengalamatan I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sistem pengalamatan I/O dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada sistem pengalamatan I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sistem pengalamatan I/O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sistem pengalamatan I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sistem pengalamatan I/O") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sistem pengalamatan I/O sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sistem pengalamatan I/O rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem interlock dan relai keselamatan terpisah dari logika proses biasa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem pengalamatan I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O</li>
    <li>Pokok kegagalan model sistem pengalamatan I/O pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem pengalamatan I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — sistem pengalamatan I/O — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem pengalamatan I/O bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem pengalamatan I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O diambil kasus yang memuat sistem pengalamatan I/O, lalu sistem pengalamatan I/O dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem pengalamatan I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem pengalamatan I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Ruang subbab sebelumnya ("Penerapan sistem pengalamatan I/O pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sistem pengalamatan I/O pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sistem pengalamatan I/O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sistem pengalamatan I/O dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sistem pengalamatan I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — sistem pengalamatan I/O — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sistem pengalamatan I/O diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sistem pengalamatan I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sistem pengalamatan I/O dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada sistem pengalamatan I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sistem pengalamatan I/O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sistem pengalamatan I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sistem pengalamatan I/O") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sistem pengalamatan I/O sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sistem pengalamatan I/O rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sistem pengalamatan I/O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sistem pengalamatan I/O dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem pengalamatan I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — sistem pengalamatan I/O — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem pengalamatan I/O bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem pengalamatan I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O diambil kasus yang memuat sistem pengalamatan I/O, lalu sistem pengalamatan I/O dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem pengalamatan I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem pengalamatan I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sistem pengalamatan I/O") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sistem pengalamatan I/O, kekeliruan khas pembaca adalah tertukar antara sistem pengalamatan I/O dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sistem pengalamatan I/O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem pengalamatan I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem pengalamatan I/O bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem pengalamatan I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O diambil kasus yang memuat sistem pengalamatan I/O, lalu sistem pengalamatan I/O dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem pengalamatan I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem pengalamatan I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O untuk dipakai pada bab berikutnya, "Teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada sistem pengalamatan I/O dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian arsitektur PLC: CPU dan memori (program, data), unit I/O dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O; Mekanisme arsitektur PLC: CPU dan memori (program, data), unit I/O langkah demi langkah; Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian arsitektur PLC: CPU dan memori (program, data), unit I/O dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arsitektur PLC: CPU — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian arsitektur PLC: CPU dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arsitektur PLC: CPU dan memori (program, data), unit I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (arsitektur PLC: CPU; memori (program; data)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arsitektur PLC: CPU dan memori (program, data), unit I/O bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arsitektur PLC: CPU dan memori (program, data), unit I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O diambil kasus yang memuat arsitektur PLC: CPU, lalu arsitektur PLC: CPU dan memori (program, data), unit I/O dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arsitektur PLC: CPU dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arsitektur PLC: CPU dan memori (program, data), unit I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, arsitektur PLC: CPU dan memori (program, data), unit I/O meletakkan bekal bagi seluruh rangkaian teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arsitektur PLC: CPU tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok hubungan dasar arsitektur PLC: CPU pada subbab ini</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arsitektur PLC: CPU dan memori (program, data), unit I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — arsitektur PLC: CPU; memori (program; data) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arsitektur PLC: CPU dan memori (program, data), unit I/O bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arsitektur PLC: CPU dan memori (program, data), unit I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O diambil kasus yang memuat arsitektur PLC: CPU, lalu arsitektur PLC: CPU dan memori (program, data), unit I/O dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arsitektur PLC: CPU dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arsitektur PLC: CPU dan memori (program, data), unit I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian arsitektur PLC: CPU dan memori (program, data), unit I/O dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme arsitektur PLC: CPU dan memori (program, data), unit I/O langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian arsitektur PLC: CPU dan memori (program, data), unit I/O dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme arsitektur PLC: CPU dan memori (program, data), unit I/O langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada arsitektur PLC: CPU dan memori (program, data), unit I/O, kekeliruan khas pembaca adalah tertukar antara arsitektur PLC: CPU dan memori (program, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme arsitektur PLC: CPU dan memori (program, data), unit I/O langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arsitektur PLC: CPU tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme arsitektur PLC: CPU dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — arsitektur PLC: CPU; memori (program; data) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O") dan subbab berikutnya ("Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada arsitektur PLC: CPU dan memori (program, data), unit I/O rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arsitektur PLC: CPU dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan arsitektur PLC: CPU dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arsitektur PLC: CPU dan memori (program, data), unit I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — arsitektur PLC: CPU; memori (program; data) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arsitektur PLC: CPU dan memori (program, data), unit I/O bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arsitektur PLC: CPU dan memori (program, data), unit I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O diambil kasus yang memuat arsitektur PLC: CPU, lalu arsitektur PLC: CPU dan memori (program, data), unit I/O dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arsitektur PLC: CPU dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arsitektur PLC: CPU dan memori (program, data), unit I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme arsitektur PLC: CPU dan memori (program, data), unit I/O langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme arsitektur PLC: CPU dan memori (program, data), unit I/O langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada arsitektur PLC: CPU dan memori (program, data), unit I/O, kekeliruan khas pembaca adalah tertukar antara arsitektur PLC: CPU dan memori (program, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arsitektur PLC: CPU tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok kegagalan model arsitektur PLC: CPU pada subbab ini</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — arsitektur PLC: CPU; memori (program; data) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arsitektur PLC: CPU tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai arsitektur PLC: CPU dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arsitektur PLC: CPU dan memori (program, data), unit I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (arsitektur PLC: CPU; memori (program; data)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O yang memuat arsitektur PLC: CPU: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada arsitektur PLC: CPU dan memori (program, data), unit I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arsitektur PLC: CPU diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model arsitektur PLC: CPU dan memori (program, data), unit I/O") dan subbab berikutnya ("Sintesis sementara mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada arsitektur PLC: CPU dan memori (program, data), unit I/O ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arsitektur PLC: CPU dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai arsitektur PLC: CPU dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — arsitektur PLC: CPU; memori (program; data) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait arsitektur PLC: CPU dan memori (program, data), unit I/O untuk dipakai pada bab berikutnya, "Keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui bukti, data, dan contoh pendukung instalasi panel dan wiring dasar; Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar; Pertanyaan terbuka terkait instalasi panel dan wiring dasar; Sejarah singkat pemahaman tentang instalasi panel dan wiring dasar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instalasi panel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung instalasi panel pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah instalasi panel dan wiring dasar, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — instalasi panel; wiring dasar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks instalasi panel dan wiring dasar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada instalasi panel dan wiring dasar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini yang memuat instalasi panel: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada instalasi panel dan wiring dasar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada instalasi panel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada instalasi panel dan wiring dasar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, instalasi panel dan wiring dasar meletakkan bekal bagi seluruh rangkaian keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instalasi panel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai instalasi panel dalam keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini</li>
    <li>Pokok wiring dasar pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instalasi panel dan wiring dasar sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (instalasi panel; wiring dasar) diurai lebih dulu, sebab kekeliruan pada keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instalasi panel dan wiring dasar diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instalasi panel dan wiring dasar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instalasi panel dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada instalasi panel dan wiring dasar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instalasi panel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instalasi panel dan wiring dasar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung instalasi panel dan wiring dasar") dan subbab berikutnya ("Pertanyaan terbuka terkait instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung instalasi panel dan wiring dasar" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait instalasi panel dan wiring dasar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instalasi panel dan wiring dasar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada instalasi panel dan wiring dasar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil instalasi panel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait instalasi panel dalam keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini</li>
    <li>Pokok wiring dasar pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah instalasi panel dan wiring dasar, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Unsur istilah yang menyusunnya (instalasi panel; wiring dasar) diurai lebih dulu, sebab kekeliruan pada keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks instalasi panel dan wiring dasar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada instalasi panel dan wiring dasar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini yang memuat instalasi panel: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada instalasi panel dan wiring dasar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada instalasi panel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada instalasi panel dan wiring dasar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang instalasi panel dan wiring dasar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instalasi panel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang instalasi panel dalam keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini</li>
    <li>Pokok wiring dasar pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instalasi panel dan wiring dasar sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — instalasi panel; wiring dasar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instalasi panel dan wiring dasar diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instalasi panel dan wiring dasar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instalasi panel dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada instalasi panel dan wiring dasar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instalasi panel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instalasi panel dan wiring dasar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait instalasi panel dan wiring dasar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait instalasi panel dan wiring dasar" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam instalasi panel dan wiring dasar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instalasi panel dan wiring dasar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil instalasi panel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam instalasi panel dalam keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini</li>
    <li>Pokok wiring dasar pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah instalasi panel dan wiring dasar, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Istilah penyusunnya — instalasi panel; wiring dasar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks instalasi panel dan wiring dasar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada instalasi panel dan wiring dasar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini yang memuat instalasi panel: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada instalasi panel dan wiring dasar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada instalasi panel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada instalasi panel dan wiring dasar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang instalasi panel dan wiring dasar" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan instalasi panel dan wiring dasar dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar sistem pengalamatan I/O". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pertanyaan terbuka seputar sistem pengalamatan I/O</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sistem pengalamatan I/O; Penerapan sistem pengalamatan I/O pada kasus nyata; Batas keabsahan dan kegagalan model sistem pengalamatan I/O. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar sistem pengalamatan I/O sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pertanyaan terbuka seputar sistem pengalamatan I/O. Pada akhir subbab, pembaca sanggup membedakan sistem pengalamatan I/O dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar sistem pengalamatan I/O.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sistem pengalamatan I/O dalam pertanyaan terbuka seputar sistem pengalamatan I/O</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem pengalamatan I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem pengalamatan I/O bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem pengalamatan I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar sistem pengalamatan I/O diambil kasus yang memuat sistem pengalamatan I/O, lalu sistem pengalamatan I/O dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem pengalamatan I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem pengalamatan I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar sistem pengalamatan I/O. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sistem pengalamatan I/O meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar sistem pengalamatan I/O. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar sistem pengalamatan I/O dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pertanyaan terbuka seputar sistem pengalamatan I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sistem pengalamatan I/O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar sistem pengalamatan I/O</li>
    <li>Pokok hubungan dasar sistem pengalamatan I/O pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sistem pengalamatan I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — sistem pengalamatan I/O — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar sistem pengalamatan I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sistem pengalamatan I/O diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sistem pengalamatan I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sistem pengalamatan I/O dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada sistem pengalamatan I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sistem pengalamatan I/O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sistem pengalamatan I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar sistem pengalamatan I/O. Ruang subbab sebelumnya ("Pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sistem pengalamatan I/O pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sistem pengalamatan I/O pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sistem pengalamatan I/O sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sistem pengalamatan I/O rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar sistem pengalamatan I/O. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sistem pengalamatan I/O pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pertanyaan terbuka seputar sistem pengalamatan I/O. Pada akhir subbab, pembaca sanggup membedakan sistem pengalamatan I/O dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar sistem pengalamatan I/O.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sistem pengalamatan I/O pada kasus nyata dalam pertanyaan terbuka seputar sistem pengalamatan I/O</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sistem pengalamatan I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sistem pengalamatan I/O diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sistem pengalamatan I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sistem pengalamatan I/O dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada sistem pengalamatan I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sistem pengalamatan I/O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sistem pengalamatan I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar sistem pengalamatan I/O. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sistem pengalamatan I/O") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sistem pengalamatan I/O sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sistem pengalamatan I/O rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar sistem pengalamatan I/O. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pertanyaan terbuka seputar sistem pengalamatan I/O. Pada akhir subbab, pembaca sanggup membedakan sistem pengalamatan I/O dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar sistem pengalamatan I/O.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar sistem pengalamatan I/O</li>
    <li>Pokok kegagalan model sistem pengalamatan I/O pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sistem pengalamatan I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — sistem pengalamatan I/O — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar sistem pengalamatan I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sistem pengalamatan I/O diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sistem pengalamatan I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sistem pengalamatan I/O dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada sistem pengalamatan I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sistem pengalamatan I/O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sistem pengalamatan I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sistem pengalamatan I/O pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sistem pengalamatan I/O pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sistem pengalamatan I/O sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pertanyaan terbuka seputar sistem pengalamatan I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sistem pengalamatan I/O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sistem pengalamatan I/O dalam pertanyaan terbuka seputar sistem pengalamatan I/O</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem pengalamatan I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — sistem pengalamatan I/O — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar sistem pengalamatan I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem pengalamatan I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem pengalamatan I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar sistem pengalamatan I/O yang memuat sistem pengalamatan I/O: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada sistem pengalamatan I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem pengalamatan I/O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem pengalamatan I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sistem pengalamatan I/O") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pertanyaan terbuka seputar sistem pengalamatan I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem pengalamatan I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sistem pengalamatan I/O dalam pertanyaan terbuka seputar sistem pengalamatan I/O</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sistem pengalamatan I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — sistem pengalamatan I/O — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar sistem pengalamatan I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sistem pengalamatan I/O diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sistem pengalamatan I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sistem pengalamatan I/O dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada sistem pengalamatan I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sistem pengalamatan I/O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sistem pengalamatan I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar sistem pengalamatan I/O. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sistem pengalamatan I/O") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sistem pengalamatan I/O sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pertanyaan terbuka seputar sistem pengalamatan I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem pengalamatan I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O dalam pertanyaan terbuka seputar sistem pengalamatan I/O</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sistem pengalamatan I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sistem pengalamatan I/O diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sistem pengalamatan I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sistem pengalamatan I/O dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada sistem pengalamatan I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sistem pengalamatan I/O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sistem pengalamatan I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar sistem pengalamatan I/O untuk dipakai pada bab berikutnya, "Model teoretis untuk PLC kompak versus modular". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sistem pengalamatan I/O sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Model teoretis untuk PLC kompak versus modular</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian PLC kompak versus modular dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar PLC kompak versus modular; Mekanisme PLC kompak versus modular langkah demi langkah; Batas keabsahan dan kegagalan model PLC kompak versus modular. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk PLC kompak versus modular sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PLC kompak versus modular dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian model teoretis untuk PLC kompak versus modular. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC kompak versus modular dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PLC kompak versus modular dalam model teoretis untuk PLC kompak versus modular</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PLC kompak versus modular dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — PLC kompak versus modular — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk PLC kompak versus modular, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PLC kompak versus modular bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PLC kompak versus modular dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk PLC kompak versus modular diambil kasus yang memuat PLC kompak versus modular, lalu PLC kompak versus modular dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PLC kompak versus modular dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PLC kompak versus modular harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk PLC kompak versus modular dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar PLC kompak versus modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PLC kompak versus modular meletakkan bekal bagi seluruh rangkaian model teoretis untuk PLC kompak versus modular. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar PLC kompak versus modular", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk PLC kompak versus modular dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar PLC kompak versus modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian model teoretis untuk PLC kompak versus modular. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC kompak versus modular tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk PLC kompak versus modular</li>
    <li>Pokok hubungan dasar PLC kompak versus modular pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC kompak versus modular, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — PLC kompak versus modular — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk PLC kompak versus modular. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC kompak versus modular.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC kompak versus modular, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk PLC kompak versus modular yang memuat PLC kompak versus modular: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada PLC kompak versus modular baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC kompak versus modular diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC kompak versus modular, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk PLC kompak versus modular. Ruang subbab sebelumnya ("Pengertian PLC kompak versus modular dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme PLC kompak versus modular langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PLC kompak versus modular dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme PLC kompak versus modular langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PLC kompak versus modular ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme PLC kompak versus modular langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian model teoretis untuk PLC kompak versus modular. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC kompak versus modular — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PLC kompak versus modular langkah demi langkah dalam model teoretis untuk PLC kompak versus modular</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC kompak versus modular, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — PLC kompak versus modular — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk PLC kompak versus modular, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC kompak versus modular.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC kompak versus modular, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk PLC kompak versus modular yang memuat PLC kompak versus modular: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada PLC kompak versus modular baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC kompak versus modular diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC kompak versus modular, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk PLC kompak versus modular dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PLC kompak versus modular") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PLC kompak versus modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PLC kompak versus modular" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PLC kompak versus modular", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PLC kompak versus modular ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model PLC kompak versus modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian model teoretis untuk PLC kompak versus modular. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PLC kompak versus modular tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk PLC kompak versus modular</li>
    <li>Pokok kegagalan model PLC kompak versus modular pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PLC kompak versus modular, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — PLC kompak versus modular — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk PLC kompak versus modular. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PLC kompak versus modular.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PLC kompak versus modular, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk PLC kompak versus modular yang memuat PLC kompak versus modular: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada PLC kompak versus modular baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PLC kompak versus modular diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PLC kompak versus modular, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk PLC kompak versus modular. Ruang subbab sebelumnya ("Mekanisme PLC kompak versus modular langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PLC kompak versus modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PLC kompak versus modular langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PLC kompak versus modular", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang PLC kompak versus modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian model teoretis untuk PLC kompak versus modular. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PLC kompak versus modular — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PLC kompak versus modular dalam model teoretis untuk PLC kompak versus modular</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PLC kompak versus modular dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Istilah penyusunnya — PLC kompak versus modular — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk PLC kompak versus modular. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PLC kompak versus modular bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PLC kompak versus modular dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk PLC kompak versus modular diambil kasus yang memuat PLC kompak versus modular, lalu PLC kompak versus modular dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PLC kompak versus modular dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PLC kompak versus modular harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk PLC kompak versus modular. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PLC kompak versus modular") dan subbab berikutnya ("Sintesis sementara mengenai PLC kompak versus modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PLC kompak versus modular" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PLC kompak versus modular", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk PLC kompak versus modular dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai PLC kompak versus modular</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PLC kompak versus modular secara tepat dalam rangkaian model teoretis untuk PLC kompak versus modular. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PLC kompak versus modular dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PLC kompak versus modular dalam model teoretis untuk PLC kompak versus modular</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PLC kompak versus modular dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Unsur istilah yang menyusunnya (PLC kompak versus modular) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk PLC kompak versus modular umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PLC kompak versus modular bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PLC kompak versus modular dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk PLC kompak versus modular diambil kasus yang memuat PLC kompak versus modular, lalu PLC kompak versus modular dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PLC kompak versus modular dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PLC kompak versus modular harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk PLC kompak versus modular. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PLC kompak versus modular") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PLC kompak versus modular" sebagai bekal masuk; tanpa bekal itu, PLC kompak versus modular kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk PLC kompak versus modular untuk dipakai pada bab berikutnya, "Pendalaman: sistem pengalamatan I/O". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan model teoretis untuk PLC kompak versus modular dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pendalaman: sistem pengalamatan I/O</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sistem pengalamatan I/O; Batas keabsahan dan kegagalan model sistem pengalamatan I/O; Salah tafsir yang lazim mengenai sistem pengalamatan I/O. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: sistem pengalamatan I/O sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pendalaman: sistem pengalamatan I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem pengalamatan I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sistem pengalamatan I/O dalam pendalaman: sistem pengalamatan I/O</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem pengalamatan I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — sistem pengalamatan I/O — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: sistem pengalamatan I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem pengalamatan I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem pengalamatan I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: sistem pengalamatan I/O yang memuat sistem pengalamatan I/O: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada sistem pengalamatan I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem pengalamatan I/O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem pengalamatan I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: sistem pengalamatan I/O. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sistem pengalamatan I/O meletakkan bekal bagi seluruh rangkaian pendalaman: sistem pengalamatan I/O. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pendalaman: sistem pengalamatan I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem pengalamatan I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: sistem pengalamatan I/O</li>
    <li>Pokok hubungan dasar sistem pengalamatan I/O pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem pengalamatan I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — sistem pengalamatan I/O — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: sistem pengalamatan I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem pengalamatan I/O bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem pengalamatan I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: sistem pengalamatan I/O diambil kasus yang memuat sistem pengalamatan I/O, lalu sistem pengalamatan I/O dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem pengalamatan I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem pengalamatan I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: sistem pengalamatan I/O dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sistem pengalamatan I/O, kekeliruan khas pembaca adalah tertukar antara sistem pengalamatan I/O dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pendalaman: sistem pengalamatan I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem pengalamatan I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: sistem pengalamatan I/O</li>
    <li>Pokok kegagalan model sistem pengalamatan I/O pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sistem pengalamatan I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — sistem pengalamatan I/O — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: sistem pengalamatan I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sistem pengalamatan I/O diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sistem pengalamatan I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sistem pengalamatan I/O dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada sistem pengalamatan I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sistem pengalamatan I/O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sistem pengalamatan I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sistem pengalamatan I/O") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sistem pengalamatan I/O sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pendalaman: sistem pengalamatan I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem pengalamatan I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sistem pengalamatan I/O dalam pendalaman: sistem pengalamatan I/O</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem pengalamatan I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada pendalaman: sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem pengalamatan I/O bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem pengalamatan I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: sistem pengalamatan I/O diambil kasus yang memuat sistem pengalamatan I/O, lalu sistem pengalamatan I/O dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem pengalamatan I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem pengalamatan I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: sistem pengalamatan I/O. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sistem pengalamatan I/O") dan subbab berikutnya ("Pertanyaan terbuka terkait sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: sistem pengalamatan I/O dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sistem pengalamatan I/O, kekeliruan khas pembaca adalah tertukar antara sistem pengalamatan I/O dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pendalaman: sistem pengalamatan I/O. Pada akhir subbab, pembaca sanggup membedakan sistem pengalamatan I/O dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: sistem pengalamatan I/O.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sistem pengalamatan I/O dalam pendalaman: sistem pengalamatan I/O</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem pengalamatan I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada pendalaman: sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem pengalamatan I/O bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem pengalamatan I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: sistem pengalamatan I/O diambil kasus yang memuat sistem pengalamatan I/O, lalu sistem pengalamatan I/O dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem pengalamatan I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem pengalamatan I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: sistem pengalamatan I/O. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sistem pengalamatan I/O") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: sistem pengalamatan I/O dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pendalaman: sistem pengalamatan I/O. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sistem pengalamatan I/O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O dalam pendalaman: sistem pengalamatan I/O</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sistem pengalamatan I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada pendalaman: sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sistem pengalamatan I/O diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sistem pengalamatan I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sistem pengalamatan I/O dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada sistem pengalamatan I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sistem pengalamatan I/O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sistem pengalamatan I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sistem pengalamatan I/O") dan subbab berikutnya ("Sintesis sementara mengenai sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sistem pengalamatan I/O sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian pendalaman: sistem pengalamatan I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sistem pengalamatan I/O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sistem pengalamatan I/O dalam pendalaman: sistem pengalamatan I/O</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem pengalamatan I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — sistem pengalamatan I/O — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: sistem pengalamatan I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem pengalamatan I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem pengalamatan I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: sistem pengalamatan I/O yang memuat sistem pengalamatan I/O: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada sistem pengalamatan I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem pengalamatan I/O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem pengalamatan I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: sistem pengalamatan I/O. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: sistem pengalamatan I/O untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan instalasi panel dan wiring dasar". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Contoh penerapan gagasan instalasi panel dan wiring dasar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian instalasi panel dan wiring dasar dan kedudukannya dalam bab ini; Penerapan instalasi panel dan wiring dasar pada kasus nyata; Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar; Pertanyaan terbuka terkait instalasi panel dan wiring dasar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan instalasi panel dan wiring dasar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian instalasi panel dan wiring dasar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian contoh penerapan gagasan instalasi panel dan wiring dasar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instalasi panel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian instalasi panel dalam contoh penerapan gagasan instalasi panel dan wiring dasar</li>
    <li>Pokok wiring dasar pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah instalasi panel dan wiring dasar, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — instalasi panel; wiring dasar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan instalasi panel dan wiring dasar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks instalasi panel dan wiring dasar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada instalasi panel dan wiring dasar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan instalasi panel dan wiring dasar yang memuat instalasi panel: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada instalasi panel dan wiring dasar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada instalasi panel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada instalasi panel dan wiring dasar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan instalasi panel dan wiring dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan instalasi panel dan wiring dasar pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, instalasi panel dan wiring dasar meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan instalasi panel dan wiring dasar. Ke depan, hasilnya diteruskan ke "Penerapan instalasi panel dan wiring dasar pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan instalasi panel dan wiring dasar pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian contoh penerapan gagasan instalasi panel dan wiring dasar. Pada akhir subbab, pembaca sanggup membedakan instalasi panel dari wiring dasar dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan instalasi panel dan wiring dasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan instalasi panel dalam contoh penerapan gagasan instalasi panel dan wiring dasar</li>
    <li>Pokok wiring dasar pada kasus nyata pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: instalasi panel dan wiring dasar dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — instalasi panel; wiring dasar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan instalasi panel dan wiring dasar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada instalasi panel dan wiring dasar bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal instalasi panel dan wiring dasar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan instalasi panel dan wiring dasar diambil kasus yang memuat instalasi panel, lalu instalasi panel dan wiring dasar dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data instalasi panel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga instalasi panel dan wiring dasar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan instalasi panel dan wiring dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian instalasi panel dan wiring dasar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian instalasi panel dan wiring dasar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan instalasi panel dan wiring dasar dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada instalasi panel dan wiring dasar, kekeliruan khas pembaca adalah tertukar antara instalasi panel dan wiring dasar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian contoh penerapan gagasan instalasi panel dan wiring dasar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instalasi panel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai instalasi panel dalam contoh penerapan gagasan instalasi panel dan wiring dasar</li>
    <li>Pokok wiring dasar pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah instalasi panel dan wiring dasar, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (instalasi panel; wiring dasar) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan instalasi panel dan wiring dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks instalasi panel dan wiring dasar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada instalasi panel dan wiring dasar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan instalasi panel dan wiring dasar yang memuat instalasi panel: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada instalasi panel dan wiring dasar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada instalasi panel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada instalasi panel dan wiring dasar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan instalasi panel dan wiring dasar. Ruang subbab sebelumnya ("Penerapan instalasi panel dan wiring dasar pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan instalasi panel dan wiring dasar pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait instalasi panel dan wiring dasar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada instalasi panel dan wiring dasar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian contoh penerapan gagasan instalasi panel dan wiring dasar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai instalasi panel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait instalasi panel dalam contoh penerapan gagasan instalasi panel dan wiring dasar</li>
    <li>Pokok wiring dasar pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instalasi panel dan wiring dasar sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — instalasi panel; wiring dasar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan instalasi panel dan wiring dasar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instalasi panel dan wiring dasar diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instalasi panel dan wiring dasar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instalasi panel dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada instalasi panel dan wiring dasar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instalasi panel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instalasi panel dan wiring dasar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan instalasi panel dan wiring dasar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai instalasi panel dan wiring dasar" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang instalasi panel dan wiring dasar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instalasi panel dan wiring dasar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang instalasi panel dan wiring dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instalasi panel dan wiring dasar secara tepat dalam rangkaian contoh penerapan gagasan instalasi panel dan wiring dasar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil instalasi panel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang instalasi panel dalam contoh penerapan gagasan instalasi panel dan wiring dasar</li>
    <li>Pokok wiring dasar pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instalasi panel dan wiring dasar sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (instalasi panel; wiring dasar) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan instalasi panel dan wiring dasar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instalasi panel dan wiring dasar diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instalasi panel dan wiring dasar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instalasi panel dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada instalasi panel dan wiring dasar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instalasi panel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instalasi panel dan wiring dasar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan instalasi panel dan wiring dasar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait instalasi panel dan wiring dasar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait instalasi panel dan wiring dasar" sebagai bekal masuk; tanpa bekal itu, instalasi panel dan wiring dasar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan instalasi panel dan wiring dasar untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instalasi panel dan wiring dasar sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program →; Penerapan siklus pemindaian (scan cycle: baca input → eksekusi program → pada kasus nyata; Pertanyaan terbuka terkait siklus pemindaian (scan cycle: baca input → eksekusi program →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai siklus pemindaian (scan cycle: baca input → eksekusi program → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: siklus pemindaian (scan cycle: baca input → eksekusi program → dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (siklus pemindaian (scan cycle: baca input → eksekusi program →) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada siklus pemindaian (scan cycle: baca input → eksekusi program → bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal siklus pemindaian (scan cycle: baca input → eksekusi program → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → diambil kasus yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu siklus pemindaian (scan cycle: baca input → eksekusi program → dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data siklus pemindaian (scan cycle: baca input → eksekusi program → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga siklus pemindaian (scan cycle: baca input → eksekusi program → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, siklus pemindaian (scan cycle: baca input → eksekusi program → meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →. Pada akhir subbab, pembaca sanggup membedakan siklus pemindaian (scan cycle: baca input → eksekusi program → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program → pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti siklus pemindaian (scan cycle: baca input → eksekusi program → sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — siklus pemindaian (scan cycle: baca input → eksekusi program → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur siklus pemindaian (scan cycle: baca input → eksekusi program → diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi siklus pemindaian (scan cycle: baca input → eksekusi program → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus siklus pemindaian (scan cycle: baca input → eksekusi program → dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada siklus pemindaian (scan cycle: baca input → eksekusi program →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data siklus pemindaian (scan cycle: baca input → eksekusi program → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang siklus pemindaian (scan cycle: baca input → eksekusi program → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab sebelumnya ("Pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan siklus pemindaian (scan cycle: baca input → eksekusi program → pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan siklus pemindaian (scan cycle: baca input → eksekusi program → pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil siklus pemindaian (scan cycle: baca input → eksekusi program → sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan siklus pemindaian (scan cycle: baca input → eksekusi program → pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil siklus pemindaian (scan cycle: baca input → eksekusi program → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan siklus pemindaian (scan cycle: baca input → eksekusi program → pada kasus nyata dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: siklus pemindaian (scan cycle: baca input → eksekusi program → dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — siklus pemindaian (scan cycle: baca input → eksekusi program → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada siklus pemindaian (scan cycle: baca input → eksekusi program → bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal siklus pemindaian (scan cycle: baca input → eksekusi program → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → diambil kasus yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu siklus pemindaian (scan cycle: baca input → eksekusi program → dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data siklus pemindaian (scan cycle: baca input → eksekusi program → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga siklus pemindaian (scan cycle: baca input → eksekusi program → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program →") dan subbab berikutnya ("Pertanyaan terbuka terkait siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung siklus pemindaian (scan cycle: baca input → eksekusi program →" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada siklus pemindaian (scan cycle: baca input → eksekusi program →, kekeliruan khas pembaca adalah tertukar antara siklus pemindaian (scan cycle: baca input → eksekusi program → dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →. Pada akhir subbab, pembaca sanggup membedakan siklus pemindaian (scan cycle: baca input → eksekusi program → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait siklus pemindaian (scan cycle: baca input → eksekusi program → dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah siklus pemindaian (scan cycle: baca input → eksekusi program →, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (siklus pemindaian (scan cycle: baca input → eksekusi program →) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks siklus pemindaian (scan cycle: baca input → eksekusi program →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada siklus pemindaian (scan cycle: baca input → eksekusi program →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada siklus pemindaian (scan cycle: baca input → eksekusi program → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada siklus pemindaian (scan cycle: baca input → eksekusi program → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan siklus pemindaian (scan cycle: baca input → eksekusi program → pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan siklus pemindaian (scan cycle: baca input → eksekusi program → pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai siklus pemindaian (scan cycle: baca input → eksekusi program → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang siklus pemindaian (scan cycle: baca input → eksekusi program → dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: siklus pemindaian (scan cycle: baca input → eksekusi program → dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (siklus pemindaian (scan cycle: baca input → eksekusi program →) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada siklus pemindaian (scan cycle: baca input → eksekusi program → bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal siklus pemindaian (scan cycle: baca input → eksekusi program → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → diambil kasus yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu siklus pemindaian (scan cycle: baca input → eksekusi program → dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data siklus pemindaian (scan cycle: baca input → eksekusi program → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga siklus pemindaian (scan cycle: baca input → eksekusi program → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait siklus pemindaian (scan cycle: baca input → eksekusi program →") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait siklus pemindaian (scan cycle: baca input → eksekusi program →" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai siklus pemindaian (scan cycle: baca input → eksekusi program → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam siklus pemindaian (scan cycle: baca input → eksekusi program → dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti siklus pemindaian (scan cycle: baca input → eksekusi program → sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — siklus pemindaian (scan cycle: baca input → eksekusi program → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur siklus pemindaian (scan cycle: baca input → eksekusi program → diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi siklus pemindaian (scan cycle: baca input → eksekusi program → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus siklus pemindaian (scan cycle: baca input → eksekusi program → dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada siklus pemindaian (scan cycle: baca input → eksekusi program →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data siklus pemindaian (scan cycle: baca input → eksekusi program → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang siklus pemindaian (scan cycle: baca input → eksekusi program → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang siklus pemindaian (scan cycle: baca input → eksekusi program →") dan subbab berikutnya ("Sintesis sementara mengenai siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang siklus pemindaian (scan cycle: baca input → eksekusi program →" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil siklus pemindaian (scan cycle: baca input → eksekusi program → sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil siklus pemindaian (scan cycle: baca input → eksekusi program → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai siklus pemindaian (scan cycle: baca input → eksekusi program → dalam perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: siklus pemindaian (scan cycle: baca input → eksekusi program → dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — siklus pemindaian (scan cycle: baca input → eksekusi program → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada siklus pemindaian (scan cycle: baca input → eksekusi program → bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal siklus pemindaian (scan cycle: baca input → eksekusi program → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → diambil kasus yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu siklus pemindaian (scan cycle: baca input → eksekusi program → dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data siklus pemindaian (scan cycle: baca input → eksekusi program → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga siklus pemindaian (scan cycle: baca input → eksekusi program → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam siklus pemindaian (scan cycle: baca input → eksekusi program →" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → untuk dipakai pada bab berikutnya, "Mekanisme di balik sistem pengalamatan I/O". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami siklus pemindaian (scan cycle: baca input → eksekusi program → dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Mekanisme di balik sistem pengalamatan I/O</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sistem pengalamatan I/O; Penerapan sistem pengalamatan I/O pada kasus nyata; Batas keabsahan dan kegagalan model sistem pengalamatan I/O. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik sistem pengalamatan I/O sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian mekanisme di balik sistem pengalamatan I/O. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sistem pengalamatan I/O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sistem pengalamatan I/O dalam mekanisme di balik sistem pengalamatan I/O</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem pengalamatan I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — sistem pengalamatan I/O — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik sistem pengalamatan I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem pengalamatan I/O bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem pengalamatan I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik sistem pengalamatan I/O diambil kasus yang memuat sistem pengalamatan I/O, lalu sistem pengalamatan I/O dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem pengalamatan I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem pengalamatan I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik sistem pengalamatan I/O. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sistem pengalamatan I/O meletakkan bekal bagi seluruh rangkaian mekanisme di balik sistem pengalamatan I/O. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik sistem pengalamatan I/O dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian mekanisme di balik sistem pengalamatan I/O. Pada akhir subbab, pembaca sanggup membedakan sistem pengalamatan I/O dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik sistem pengalamatan I/O.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik sistem pengalamatan I/O</li>
    <li>Pokok hubungan dasar sistem pengalamatan I/O pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem pengalamatan I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem pengalamatan I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem pengalamatan I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik sistem pengalamatan I/O yang memuat sistem pengalamatan I/O: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada sistem pengalamatan I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem pengalamatan I/O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem pengalamatan I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik sistem pengalamatan I/O. Ruang subbab sebelumnya ("Pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sistem pengalamatan I/O pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sistem pengalamatan I/O dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sistem pengalamatan I/O pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sistem pengalamatan I/O ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sistem pengalamatan I/O pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian mekanisme di balik sistem pengalamatan I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem pengalamatan I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sistem pengalamatan I/O pada kasus nyata dalam mekanisme di balik sistem pengalamatan I/O</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem pengalamatan I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — sistem pengalamatan I/O — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik sistem pengalamatan I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem pengalamatan I/O bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem pengalamatan I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik sistem pengalamatan I/O diambil kasus yang memuat sistem pengalamatan I/O, lalu sistem pengalamatan I/O dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem pengalamatan I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem pengalamatan I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik sistem pengalamatan I/O. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sistem pengalamatan I/O") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik sistem pengalamatan I/O dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sistem pengalamatan I/O, kekeliruan khas pembaca adalah tertukar antara sistem pengalamatan I/O dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian mekanisme di balik sistem pengalamatan I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem pengalamatan I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik sistem pengalamatan I/O</li>
    <li>Pokok kegagalan model sistem pengalamatan I/O pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem pengalamatan I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — sistem pengalamatan I/O — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik sistem pengalamatan I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem pengalamatan I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem pengalamatan I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik sistem pengalamatan I/O yang memuat sistem pengalamatan I/O: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada sistem pengalamatan I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem pengalamatan I/O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem pengalamatan I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik sistem pengalamatan I/O. Ruang subbab sebelumnya ("Penerapan sistem pengalamatan I/O pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sistem pengalamatan I/O pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian mekanisme di balik sistem pengalamatan I/O. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sistem pengalamatan I/O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sistem pengalamatan I/O dalam mekanisme di balik sistem pengalamatan I/O</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem pengalamatan I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem pengalamatan I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem pengalamatan I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik sistem pengalamatan I/O yang memuat sistem pengalamatan I/O: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada sistem pengalamatan I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem pengalamatan I/O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem pengalamatan I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik sistem pengalamatan I/O. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sistem pengalamatan I/O") dan subbab berikutnya ("Sintesis sementara mengenai sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian mekanisme di balik sistem pengalamatan I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sistem pengalamatan I/O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sistem pengalamatan I/O dalam mekanisme di balik sistem pengalamatan I/O</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem pengalamatan I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — sistem pengalamatan I/O — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik sistem pengalamatan I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem pengalamatan I/O bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem pengalamatan I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik sistem pengalamatan I/O diambil kasus yang memuat sistem pengalamatan I/O, lalu sistem pengalamatan I/O dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem pengalamatan I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem pengalamatan I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik sistem pengalamatan I/O untuk dipakai pada bab berikutnya, "Sistem pengalamatan I/O". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik sistem pengalamatan I/O dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sistem pengalamatan I/O</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar sistem pengalamatan I/O; Mekanisme sistem pengalamatan I/O langkah demi langkah; Pertanyaan terbuka terkait sistem pengalamatan I/O; Sejarah singkat pemahaman tentang sistem pengalamatan I/O. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem pengalamatan I/O sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian sistem pengalamatan I/O. Pada akhir subbab, pembaca sanggup membedakan sistem pengalamatan I/O dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sistem pengalamatan I/O.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sistem pengalamatan I/O</li>
    <li>Pokok hubungan dasar sistem pengalamatan I/O pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem pengalamatan I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem pengalamatan I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem pengalamatan I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sistem pengalamatan I/O yang memuat sistem pengalamatan I/O: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada sistem pengalamatan I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem pengalamatan I/O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem pengalamatan I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sistem pengalamatan I/O. Ruang subbab berikutnya ("Mekanisme sistem pengalamatan I/O langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sistem pengalamatan I/O meletakkan bekal bagi seluruh rangkaian sistem pengalamatan I/O. Ke depan, hasilnya diteruskan ke "Mekanisme sistem pengalamatan I/O langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sistem pengalamatan I/O ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (interlock dan relai keselamatan terpisah dari logika proses biasa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sistem pengalamatan I/O langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian sistem pengalamatan I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sistem pengalamatan I/O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sistem pengalamatan I/O langkah demi langkah dalam sistem pengalamatan I/O</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem pengalamatan I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem pengalamatan I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem pengalamatan I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sistem pengalamatan I/O yang memuat sistem pengalamatan I/O: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada sistem pengalamatan I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem pengalamatan I/O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem pengalamatan I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sistem pengalamatan I/O. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sistem pengalamatan I/O") dan subbab berikutnya ("Pertanyaan terbuka terkait sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sistem pengalamatan I/O ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (interlock dan relai keselamatan terpisah dari logika proses biasa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian sistem pengalamatan I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem pengalamatan I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sistem pengalamatan I/O dalam sistem pengalamatan I/O</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem pengalamatan I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — sistem pengalamatan I/O — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sistem pengalamatan I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem pengalamatan I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem pengalamatan I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sistem pengalamatan I/O yang memuat sistem pengalamatan I/O: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada sistem pengalamatan I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem pengalamatan I/O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem pengalamatan I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sistem pengalamatan I/O langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sistem pengalamatan I/O langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian sistem pengalamatan I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sistem pengalamatan I/O tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sistem pengalamatan I/O dalam sistem pengalamatan I/O</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sistem pengalamatan I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (sistem pengalamatan I/O) diurai lebih dulu, sebab kekeliruan pada sistem pengalamatan I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sistem pengalamatan I/O diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sistem pengalamatan I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sistem pengalamatan I/O dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada sistem pengalamatan I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sistem pengalamatan I/O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sistem pengalamatan I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sistem pengalamatan I/O. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sistem pengalamatan I/O") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sistem pengalamatan I/O sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem pengalamatan I/O secara tepat dalam rangkaian sistem pengalamatan I/O. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sistem pengalamatan I/O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sistem pengalamatan I/O dalam sistem pengalamatan I/O</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem pengalamatan I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — sistem pengalamatan I/O — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sistem pengalamatan I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem pengalamatan I/O bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem pengalamatan I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sistem pengalamatan I/O diambil kasus yang memuat sistem pengalamatan I/O, lalu sistem pengalamatan I/O dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem pengalamatan I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem pengalamatan I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sistem pengalamatan I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sistem pengalamatan I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sistem pengalamatan I/O" sebagai bekal masuk; tanpa bekal itu, sistem pengalamatan I/O kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sistem pengalamatan I/O untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sistem pengalamatan I/O dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program →; Mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah; Batas keabsahan dan kegagalan model siklus pemindaian (scan cycle: baca input → eksekusi program →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai siklus pemindaian (scan cycle: baca input → eksekusi program → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: siklus pemindaian (scan cycle: baca input → eksekusi program → dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — siklus pemindaian (scan cycle: baca input → eksekusi program → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada siklus pemindaian (scan cycle: baca input → eksekusi program → bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal siklus pemindaian (scan cycle: baca input → eksekusi program → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program → diambil kasus yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu siklus pemindaian (scan cycle: baca input → eksekusi program → dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data siklus pemindaian (scan cycle: baca input → eksekusi program → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga siklus pemindaian (scan cycle: baca input → eksekusi program → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, siklus pemindaian (scan cycle: baca input → eksekusi program → meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program → dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok siklus pemindaian (scan cycle: baca input → eksekusi program → tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Pokok hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program → pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti siklus pemindaian (scan cycle: baca input → eksekusi program → sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — siklus pemindaian (scan cycle: baca input → eksekusi program → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur siklus pemindaian (scan cycle: baca input → eksekusi program → diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi siklus pemindaian (scan cycle: baca input → eksekusi program → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus siklus pemindaian (scan cycle: baca input → eksekusi program → dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada siklus pemindaian (scan cycle: baca input → eksekusi program →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data siklus pemindaian (scan cycle: baca input → eksekusi program → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang siklus pemindaian (scan cycle: baca input → eksekusi program → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab sebelumnya ("Pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian siklus pemindaian (scan cycle: baca input → eksekusi program → dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil siklus pemindaian (scan cycle: baca input → eksekusi program → sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada siklus pemindaian (scan cycle: baca input → eksekusi program → rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai siklus pemindaian (scan cycle: baca input → eksekusi program → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti siklus pemindaian (scan cycle: baca input → eksekusi program → sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — siklus pemindaian (scan cycle: baca input → eksekusi program → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur siklus pemindaian (scan cycle: baca input → eksekusi program → diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi siklus pemindaian (scan cycle: baca input → eksekusi program → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus siklus pemindaian (scan cycle: baca input → eksekusi program → dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada siklus pemindaian (scan cycle: baca input → eksekusi program →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data siklus pemindaian (scan cycle: baca input → eksekusi program → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang siklus pemindaian (scan cycle: baca input → eksekusi program → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program →") dan subbab berikutnya ("Batas keabsahan dan kegagalan model siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar siklus pemindaian (scan cycle: baca input → eksekusi program →" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil siklus pemindaian (scan cycle: baca input → eksekusi program → sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada siklus pemindaian (scan cycle: baca input → eksekusi program → rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil siklus pemindaian (scan cycle: baca input → eksekusi program → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Pokok kegagalan model siklus pemindaian (scan cycle: baca input → eksekusi program → pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah siklus pemindaian (scan cycle: baca input → eksekusi program →, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — siklus pemindaian (scan cycle: baca input → eksekusi program → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks siklus pemindaian (scan cycle: baca input → eksekusi program →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada siklus pemindaian (scan cycle: baca input → eksekusi program →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program → yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada siklus pemindaian (scan cycle: baca input → eksekusi program → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada siklus pemindaian (scan cycle: baca input → eksekusi program → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab sebelumnya ("Mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme siklus pemindaian (scan cycle: baca input → eksekusi program → langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Pada akhir subbab, pembaca sanggup membedakan siklus pemindaian (scan cycle: baca input → eksekusi program → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan siklus pemindaian (scan cycle: baca input → eksekusi program → dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: siklus pemindaian (scan cycle: baca input → eksekusi program → dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — siklus pemindaian (scan cycle: baca input → eksekusi program → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada siklus pemindaian (scan cycle: baca input → eksekusi program → bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal siklus pemindaian (scan cycle: baca input → eksekusi program → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program → diambil kasus yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu siklus pemindaian (scan cycle: baca input → eksekusi program → dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data siklus pemindaian (scan cycle: baca input → eksekusi program → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga siklus pemindaian (scan cycle: baca input → eksekusi program → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model siklus pemindaian (scan cycle: baca input → eksekusi program →") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model siklus pemindaian (scan cycle: baca input → eksekusi program →" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam siklus pemindaian (scan cycle: baca input → eksekusi program →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program → dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada siklus pemindaian (scan cycle: baca input → eksekusi program →, kekeliruan khas pembaca adalah tertukar antara siklus pemindaian (scan cycle: baca input → eksekusi program → dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam siklus pemindaian (scan cycle: baca input → eksekusi program →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan siklus pemindaian (scan cycle: baca input → eksekusi program → secara tepat dalam rangkaian contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil siklus pemindaian (scan cycle: baca input → eksekusi program → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam siklus pemindaian (scan cycle: baca input → eksekusi program → dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah siklus pemindaian (scan cycle: baca input → eksekusi program →, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — siklus pemindaian (scan cycle: baca input → eksekusi program → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks siklus pemindaian (scan cycle: baca input → eksekusi program →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada siklus pemindaian (scan cycle: baca input → eksekusi program →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program → yang memuat siklus pemindaian (scan cycle: baca input → eksekusi program →: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada siklus pemindaian (scan cycle: baca input → eksekusi program → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada siklus pemindaian (scan cycle: baca input → eksekusi program → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada siklus pemindaian (scan cycle: baca input → eksekusi program →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program →. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan siklus pemindaian (scan cycle: baca input → eksekusi program →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan siklus pemindaian (scan cycle: baca input → eksekusi program →" sebagai bekal masuk; tanpa bekal itu, siklus pemindaian (scan cycle: baca input → eksekusi program → kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan siklus pemindaian (scan cycle: baca input → eksekusi program → untuk dipakai pada bab berikutnya, "Teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dan kedudukannya dalam bab ini; Mekanisme kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) langkah demi langkah; Batas keabsahan dan kegagalan model kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol); Perbandingan dengan pendekatan lain dalam kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) secara tepat dalam rangkaian teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kriteria pemilihan PLC (jumlah I/O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kriteria pemilihan PLC (jumlah I/O dalam teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)</li>
    <li>Pokok memori pada subbab ini</li>
    <li>Pokok kecepatan pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (kriteria pemilihan PLC (jumlah I/O; memori; kecepatan) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) diambil kasus yang memuat kriteria pemilihan PLC (jumlah I/O, lalu kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kriteria pemilihan PLC (jumlah I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol). Ruang subbab berikutnya ("Mekanisme kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol). Ke depan, hasilnya diteruskan ke "Mekanisme kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) secara tepat dalam rangkaian teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kriteria pemilihan PLC (jumlah I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kriteria pemilihan PLC (jumlah I/O dalam teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)</li>
    <li>Pokok memori pada subbab ini</li>
    <li>Pokok kecepatan pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — kriteria pemilihan PLC (jumlah I/O; memori; kecepatan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) diambil kasus yang memuat kriteria pemilihan PLC (jumlah I/O, lalu kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kriteria pemilihan PLC (jumlah I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol), kekeliruan khas pembaca adalah tertukar antara kriteria pemilihan PLC (jumlah I/O dan memori, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) secara tepat dalam rangkaian teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kriteria pemilihan PLC (jumlah I/O dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)</li>
    <li>Pokok kegagalan model kriteria pemilihan PLC (jumlah I/O pada subbab ini</li>
    <li>Pokok memori pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (kriteria pemilihan PLC (jumlah I/O; memori; kecepatan) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kriteria pemilihan PLC (jumlah I/O dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kriteria pemilihan PLC (jumlah I/O yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) secara tepat dalam rangkaian teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kriteria pemilihan PLC (jumlah I/O — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kriteria pemilihan PLC (jumlah I/O dalam teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)</li>
    <li>Pokok memori pada subbab ini</li>
    <li>Pokok kecepatan pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Istilah penyusunnya — kriteria pemilihan PLC (jumlah I/O; memori; kecepatan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) diambil kasus yang memuat kriteria pemilihan PLC (jumlah I/O, lalu kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kriteria pemilihan PLC (jumlah I/O dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)") dan subbab berikutnya ("Sintesis sementara mengenai kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)" sebagai bekal masuk; tanpa bekal itu, kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) secara tepat dalam rangkaian teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol). Pada akhir subbab, pembaca sanggup membedakan kriteria pemilihan PLC (jumlah I/O dari memori dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kriteria pemilihan PLC (jumlah I/O dalam teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)</li>
    <li>Pokok memori pada subbab ini</li>
    <li>Pokok kecepatan pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Unsur istilah yang menyusunnya (kriteria pemilihan PLC (jumlah I/O; memori; kecepatan) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) yang memuat kriteria pemilihan PLC (jumlah I/O: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kriteria pemilihan PLC (jumlah I/O diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol)" sebagai bekal masuk; tanpa bekal itu, kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait kriteria pemilihan PLC (jumlah I/O, memori, kecepatan, protokol) untuk dipakai pada bab berikutnya, "Mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian arsitektur PLC: CPU dan memori (program, data), unit I/O dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O; Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata; Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian arsitektur PLC: CPU dan memori (program, data), unit I/O dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Pada akhir subbab, pembaca sanggup membedakan arsitektur PLC: CPU dari memori (program dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian arsitektur PLC: CPU dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — arsitektur PLC: CPU; memori (program; data) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, arsitektur PLC: CPU dan memori (program, data), unit I/O meletakkan bekal bagi seluruh rangkaian mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok arsitektur PLC: CPU tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung arsitektur PLC: CPU pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: arsitektur PLC: CPU dan memori (program, data), unit I/O dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (arsitektur PLC: CPU; memori (program; data)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada arsitektur PLC: CPU dan memori (program, data), unit I/O bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal arsitektur PLC: CPU dan memori (program, data), unit I/O dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O diambil kasus yang memuat arsitektur PLC: CPU, lalu arsitektur PLC: CPU dan memori (program, data), unit I/O dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data arsitektur PLC: CPU dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga arsitektur PLC: CPU dan memori (program, data), unit I/O harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Pengertian arsitektur PLC: CPU dan memori (program, data), unit I/O dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian arsitektur PLC: CPU dan memori (program, data), unit I/O dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arsitektur PLC: CPU — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan arsitektur PLC: CPU dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arsitektur PLC: CPU dan memori (program, data), unit I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — arsitektur PLC: CPU; memori (program; data) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O yang memuat arsitektur PLC: CPU: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada arsitektur PLC: CPU dan memori (program, data), unit I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arsitektur PLC: CPU diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O") dan subbab berikutnya ("Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada arsitektur PLC: CPU dan memori (program, data), unit I/O ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arsitektur PLC: CPU dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait arsitektur PLC: CPU dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah arsitektur PLC: CPU dan memori (program, data), unit I/O, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — arsitektur PLC: CPU; memori (program; data) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks arsitektur PLC: CPU dan memori (program, data), unit I/O.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O yang memuat arsitektur PLC: CPU: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada arsitektur PLC: CPU dan memori (program, data), unit I/O baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada arsitektur PLC: CPU diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan arsitektur PLC: CPU dan memori (program, data), unit I/O pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil arsitektur PLC: CPU dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam arsitektur PLC: CPU dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — arsitektur PLC: CPU; memori (program; data) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O") dan subbab berikutnya ("Sintesis sementara mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai arsitektur PLC: CPU dan memori (program, data), unit I/O</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan arsitektur PLC: CPU dan memori (program, data), unit I/O secara tepat dalam rangkaian mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai arsitektur PLC: CPU — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai arsitektur PLC: CPU dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O</li>
    <li>Pokok memori (program pada subbab ini</li>
    <li>Pokok data) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti arsitektur PLC: CPU dan memori (program, data), unit I/O sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — arsitektur PLC: CPU; memori (program; data) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur arsitektur PLC: CPU dan memori (program, data), unit I/O diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi arsitektur PLC: CPU dan memori (program, data), unit I/O pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus arsitektur PLC: CPU dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada arsitektur PLC: CPU dan memori (program, data), unit I/O, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data arsitektur PLC: CPU yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang arsitektur PLC: CPU dan memori (program, data), unit I/O dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam arsitektur PLC: CPU dan memori (program, data), unit I/O") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam arsitektur PLC: CPU dan memori (program, data), unit I/O" sebagai bekal masuk; tanpa bekal itu, arsitektur PLC: CPU dan memori (program, data), unit I/O kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik arsitektur PLC: CPU dan memori (program, data), unit I/O untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil arsitektur PLC: CPU dan memori (program, data), unit I/O sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem interlock dan relai keselamatan terpisah dari logika proses biasa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: di Dalam Kotak Abu-abu: CPU, I/O, dan Siklus Pemindaian PLC. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok PLC, SCADA, dan Otomasi Pabrik. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
