<h1>POU dan Function Block: Organisasi Program PLC yang Modular</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Program organization unit (POU): program, function block (FB), function; instansiasi FB dan pemakaian ulang kode; standar penamaan variabel dan komentar; task dan prioritas; terstruktur data (UDT/DUT); dokumentasi kode (komentar, cross-reference); prinsip modularitas dan keterujian; kontrol versi dan backup proyek tingkat pengantar. TIDAK membahas manajemen proyek perangkat lunak skala besar (di luar cakupan seri ini), tidak membahas manajemen perubahan dokumen desain (milik rumpun Metodologi Perancangan Produk di Konstruksi dan Perancangan Mekanikal), dan tidak membahas git/rekayasa perangkat lunak umum (di luar cakupan seri ini)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB)". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: POU dan Function Block: Organisasi Program PLC yang Modular dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian program organization unit (POU): program, function block (FB) dan kedudukannya dalam bab ini; Penerapan program organization unit (POU): program, function block (FB) pada kasus nyata; Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB); Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian program organization unit (POU): program, function block (FB) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil program organization unit (POU): program dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian program organization unit (POU): program dalam sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: program organization unit (POU): program, function block (FB) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — program organization unit (POU): program; function block (FB) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada program organization unit (POU): program, function block (FB) bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal program organization unit (POU): program, function block (FB) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) diambil kasus yang memuat program organization unit (POU): program, lalu program organization unit (POU): program, function block (FB) dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program organization unit (POU): program dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga program organization unit (POU): program, function block (FB) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB). Ruang subbab berikutnya ("Penerapan program organization unit (POU): program, function block (FB) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, program organization unit (POU): program, function block (FB) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB). Ke depan, hasilnya diteruskan ke "Penerapan program organization unit (POU): program, function block (FB) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan program organization unit (POU): program, function block (FB) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB). Pada akhir subbab, pembaca sanggup membedakan program organization unit (POU): program dari function block (FB) dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan program organization unit (POU): program dalam sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah program organization unit (POU): program, function block (FB), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — program organization unit (POU): program; function block (FB) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks program organization unit (POU): program, function block (FB).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada program organization unit (POU): program, function block (FB), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) yang memuat program organization unit (POU): program: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada program organization unit (POU): program, function block (FB) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program organization unit (POU): program diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada program organization unit (POU): program, function block (FB), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian program organization unit (POU): program, function block (FB) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian program organization unit (POU): program, function block (FB) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada program organization unit (POU): program, function block (FB) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (HMI menampilkan proses dan alarm; historian menyimpan data historis); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai program organization unit (POU): program — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai program organization unit (POU): program dalam sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah program organization unit (POU): program, function block (FB), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (program organization unit (POU): program; function block (FB)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks program organization unit (POU): program, function block (FB).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada program organization unit (POU): program, function block (FB), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) yang memuat program organization unit (POU): program: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada program organization unit (POU): program, function block (FB) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program organization unit (POU): program diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada program organization unit (POU): program, function block (FB), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Penerapan program organization unit (POU): program, function block (FB) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan program organization unit (POU): program, function block (FB) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada program organization unit (POU): program, function block (FB) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok program organization unit (POU): program tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang program organization unit (POU): program dalam sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: program organization unit (POU): program, function block (FB) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (program organization unit (POU): program; function block (FB)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada program organization unit (POU): program, function block (FB) bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal program organization unit (POU): program, function block (FB) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) diambil kasus yang memuat program organization unit (POU): program, lalu program organization unit (POU): program, function block (FB) dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program organization unit (POU): program dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga program organization unit (POU): program, function block (FB) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil program organization unit (POU): program dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam program organization unit (POU): program dalam sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: program organization unit (POU): program, function block (FB) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — program organization unit (POU): program; function block (FB) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada program organization unit (POU): program, function block (FB) bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal program organization unit (POU): program, function block (FB) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) diambil kasus yang memuat program organization unit (POU): program, lalu program organization unit (POU): program, function block (FB) dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program organization unit (POU): program dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga program organization unit (POU): program, function block (FB) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) untuk dipakai pada bab berikutnya, "Instansiasi FB dan pemakaian ulang kode". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang program organization unit (POU): program, function block (FB) dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Instansiasi FB dan pemakaian ulang kode</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar instansiasi FB dan pemakaian ulang kode; Mekanisme instansiasi FB dan pemakaian ulang kode langkah demi langkah; Salah tafsir yang lazim mengenai instansiasi FB dan pemakaian ulang kode; Pertanyaan terbuka terkait instansiasi FB dan pemakaian ulang kode. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan instansiasi FB dan pemakaian ulang kode sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar instansiasi FB dan pemakaian ulang kode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instansiasi FB dan pemakaian ulang kode secara tepat dalam rangkaian instansiasi FB dan pemakaian ulang kode. Pada akhir subbab, pembaca sanggup membedakan instansiasi FB dari pemakaian ulang kode dan memilih pendekatan yang tepat untuk masing-masing di dalam instansiasi FB dan pemakaian ulang kode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam instansiasi FB dan pemakaian ulang kode</li>
    <li>Pokok hubungan dasar instansiasi FB pada subbab ini</li>
    <li>Pokok pemakaian ulang kode pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: instansiasi FB dan pemakaian ulang kode dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Istilah penyusunnya — instansiasi FB; pemakaian ulang kode — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam instansiasi FB dan pemakaian ulang kode. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada instansiasi FB dan pemakaian ulang kode bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal instansiasi FB dan pemakaian ulang kode dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi instansiasi FB dan pemakaian ulang kode diambil kasus yang memuat instansiasi FB, lalu instansiasi FB dan pemakaian ulang kode dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data instansiasi FB dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga instansiasi FB dan pemakaian ulang kode harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini instansiasi FB dan pemakaian ulang kode dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme instansiasi FB dan pemakaian ulang kode langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, instansiasi FB dan pemakaian ulang kode meletakkan bekal bagi seluruh rangkaian instansiasi FB dan pemakaian ulang kode. Ke depan, hasilnya diteruskan ke "Mekanisme instansiasi FB dan pemakaian ulang kode langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan instansiasi FB dan pemakaian ulang kode dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada instansiasi FB dan pemakaian ulang kode, kekeliruan khas pembaca adalah tertukar antara instansiasi FB dan pemakaian ulang kode, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme instansiasi FB dan pemakaian ulang kode langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instansiasi FB dan pemakaian ulang kode secara tepat dalam rangkaian instansiasi FB dan pemakaian ulang kode. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil instansiasi FB dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme instansiasi FB dalam instansiasi FB dan pemakaian ulang kode</li>
    <li>Pokok pemakaian ulang kode langkah demi langkah pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instansiasi FB dan pemakaian ulang kode sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — instansiasi FB; pemakaian ulang kode — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di instansiasi FB dan pemakaian ulang kode, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instansiasi FB dan pemakaian ulang kode diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instansiasi FB dan pemakaian ulang kode pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instansiasi FB dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada instansiasi FB dan pemakaian ulang kode, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instansiasi FB yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instansiasi FB dan pemakaian ulang kode dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini instansiasi FB dan pemakaian ulang kode dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar instansiasi FB dan pemakaian ulang kode") dan subbab berikutnya ("Salah tafsir yang lazim mengenai instansiasi FB dan pemakaian ulang kode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar instansiasi FB dan pemakaian ulang kode" sebagai bekal masuk; tanpa bekal itu, instansiasi FB dan pemakaian ulang kode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai instansiasi FB dan pemakaian ulang kode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instansiasi FB dan pemakaian ulang kode sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada instansiasi FB dan pemakaian ulang kode rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam instansiasi FB dan pemakaian ulang kode. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai instansiasi FB dan pemakaian ulang kode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instansiasi FB dan pemakaian ulang kode secara tepat dalam rangkaian instansiasi FB dan pemakaian ulang kode. Pada akhir subbab, pembaca sanggup membedakan instansiasi FB dari pemakaian ulang kode dan memilih pendekatan yang tepat untuk masing-masing di dalam instansiasi FB dan pemakaian ulang kode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai instansiasi FB dalam instansiasi FB dan pemakaian ulang kode</li>
    <li>Pokok pemakaian ulang kode pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instansiasi FB dan pemakaian ulang kode sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — instansiasi FB; pemakaian ulang kode — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di instansiasi FB dan pemakaian ulang kode, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instansiasi FB dan pemakaian ulang kode diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instansiasi FB dan pemakaian ulang kode pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instansiasi FB dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada instansiasi FB dan pemakaian ulang kode, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instansiasi FB yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instansiasi FB dan pemakaian ulang kode dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam instansiasi FB dan pemakaian ulang kode. Ruang subbab sebelumnya ("Mekanisme instansiasi FB dan pemakaian ulang kode langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait instansiasi FB dan pemakaian ulang kode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme instansiasi FB dan pemakaian ulang kode langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, instansiasi FB dan pemakaian ulang kode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait instansiasi FB dan pemakaian ulang kode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instansiasi FB dan pemakaian ulang kode sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada instansiasi FB dan pemakaian ulang kode rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam instansiasi FB dan pemakaian ulang kode. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait instansiasi FB dan pemakaian ulang kode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instansiasi FB dan pemakaian ulang kode secara tepat dalam rangkaian instansiasi FB dan pemakaian ulang kode. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok instansiasi FB tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait instansiasi FB dalam instansiasi FB dan pemakaian ulang kode</li>
    <li>Pokok pemakaian ulang kode pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: instansiasi FB dan pemakaian ulang kode dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — instansiasi FB; pemakaian ulang kode — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di instansiasi FB dan pemakaian ulang kode, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada instansiasi FB dan pemakaian ulang kode bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal instansiasi FB dan pemakaian ulang kode dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi instansiasi FB dan pemakaian ulang kode diambil kasus yang memuat instansiasi FB, lalu instansiasi FB dan pemakaian ulang kode dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data instansiasi FB dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga instansiasi FB dan pemakaian ulang kode harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini instansiasi FB dan pemakaian ulang kode dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai instansiasi FB dan pemakaian ulang kode") dan subbab berikutnya ("Sejarah singkat pemahaman tentang instansiasi FB dan pemakaian ulang kode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai instansiasi FB dan pemakaian ulang kode" sebagai bekal masuk; tanpa bekal itu, instansiasi FB dan pemakaian ulang kode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang instansiasi FB dan pemakaian ulang kode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan instansiasi FB dan pemakaian ulang kode dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang instansiasi FB dan pemakaian ulang kode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instansiasi FB dan pemakaian ulang kode secara tepat dalam rangkaian instansiasi FB dan pemakaian ulang kode. Pada akhir subbab, pembaca sanggup membedakan instansiasi FB dari pemakaian ulang kode dan memilih pendekatan yang tepat untuk masing-masing di dalam instansiasi FB dan pemakaian ulang kode.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang instansiasi FB dalam instansiasi FB dan pemakaian ulang kode</li>
    <li>Pokok pemakaian ulang kode pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti instansiasi FB dan pemakaian ulang kode sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — instansiasi FB; pemakaian ulang kode — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di instansiasi FB dan pemakaian ulang kode, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur instansiasi FB dan pemakaian ulang kode diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi instansiasi FB dan pemakaian ulang kode pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus instansiasi FB dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada instansiasi FB dan pemakaian ulang kode, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data instansiasi FB yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang instansiasi FB dan pemakaian ulang kode dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini instansiasi FB dan pemakaian ulang kode dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait instansiasi FB dan pemakaian ulang kode") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan instansiasi FB dan pemakaian ulang kode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait instansiasi FB dan pemakaian ulang kode" sebagai bekal masuk; tanpa bekal itu, instansiasi FB dan pemakaian ulang kode kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan instansiasi FB dan pemakaian ulang kode", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil instansiasi FB dan pemakaian ulang kode sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan instansiasi FB dan pemakaian ulang kode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan instansiasi FB dan pemakaian ulang kode secara tepat dalam rangkaian instansiasi FB dan pemakaian ulang kode. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil instansiasi FB dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan instansiasi FB dalam instansiasi FB dan pemakaian ulang kode</li>
    <li>Pokok pemakaian ulang kode pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: instansiasi FB dan pemakaian ulang kode dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — instansiasi FB; pemakaian ulang kode — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam instansiasi FB dan pemakaian ulang kode. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada instansiasi FB dan pemakaian ulang kode bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal instansiasi FB dan pemakaian ulang kode dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi instansiasi FB dan pemakaian ulang kode diambil kasus yang memuat instansiasi FB, lalu instansiasi FB dan pemakaian ulang kode dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data instansiasi FB dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga instansiasi FB dan pemakaian ulang kode harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam instansiasi FB dan pemakaian ulang kode. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang instansiasi FB dan pemakaian ulang kode") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang instansiasi FB dan pemakaian ulang kode" sebagai bekal masuk; tanpa bekal itu, instansiasi FB dan pemakaian ulang kode kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal instansiasi FB dan pemakaian ulang kode untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB)". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan instansiasi FB dan pemakaian ulang kode dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada instansiasi FB dan pemakaian ulang kode, kekeliruan khas pembaca adalah tertukar antara instansiasi FB dan pemakaian ulang kode, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian program organization unit (POU): program, function block (FB) dan kedudukannya dalam bab ini; Mekanisme program organization unit (POU): program, function block (FB) langkah demi langkah; Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB); Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian program organization unit (POU): program, function block (FB) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Pada akhir subbab, pembaca sanggup membedakan program organization unit (POU): program dari function block (FB) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian program organization unit (POU): program dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah program organization unit (POU): program, function block (FB), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — program organization unit (POU): program; function block (FB) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks program organization unit (POU): program, function block (FB).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada program organization unit (POU): program, function block (FB), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB) yang memuat program organization unit (POU): program: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada program organization unit (POU): program, function block (FB) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program organization unit (POU): program diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada program organization unit (POU): program, function block (FB), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Ruang subbab berikutnya ("Mekanisme program organization unit (POU): program, function block (FB) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, program organization unit (POU): program, function block (FB) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Ke depan, hasilnya diteruskan ke "Mekanisme program organization unit (POU): program, function block (FB) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme program organization unit (POU): program, function block (FB) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok program organization unit (POU): program tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme program organization unit (POU): program dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah program organization unit (POU): program, function block (FB), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (program organization unit (POU): program; function block (FB)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks program organization unit (POU): program, function block (FB).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada program organization unit (POU): program, function block (FB), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB) yang memuat program organization unit (POU): program: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada program organization unit (POU): program, function block (FB) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program organization unit (POU): program diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada program organization unit (POU): program, function block (FB), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Pengertian program organization unit (POU): program, function block (FB) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian program organization unit (POU): program, function block (FB) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada program organization unit (POU): program, function block (FB) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Pada akhir subbab, pembaca sanggup membedakan program organization unit (POU): program dari function block (FB) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung program organization unit (POU): program pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah program organization unit (POU): program, function block (FB), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (program organization unit (POU): program; function block (FB)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks program organization unit (POU): program, function block (FB).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada program organization unit (POU): program, function block (FB), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB) yang memuat program organization unit (POU): program: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada program organization unit (POU): program, function block (FB) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program organization unit (POU): program diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada program organization unit (POU): program, function block (FB), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme program organization unit (POU): program, function block (FB) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme program organization unit (POU): program, function block (FB) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil program organization unit (POU): program dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai program organization unit (POU): program dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah program organization unit (POU): program, function block (FB), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — program organization unit (POU): program; function block (FB) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks program organization unit (POU): program, function block (FB).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada program organization unit (POU): program, function block (FB), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB) yang memuat program organization unit (POU): program: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada program organization unit (POU): program, function block (FB) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program organization unit (POU): program diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada program organization unit (POU): program, function block (FB), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada program organization unit (POU): program, function block (FB) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Pada akhir subbab, pembaca sanggup membedakan program organization unit (POU): program dari function block (FB) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang program organization unit (POU): program dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah program organization unit (POU): program, function block (FB), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (program organization unit (POU): program; function block (FB)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks program organization unit (POU): program, function block (FB).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada program organization unit (POU): program, function block (FB), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB) yang memuat program organization unit (POU): program: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada program organization unit (POU): program, function block (FB) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program organization unit (POU): program diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada program organization unit (POU): program, function block (FB), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Pada akhir subbab, pembaca sanggup membedakan program organization unit (POU): program dari function block (FB) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam program organization unit (POU): program dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti program organization unit (POU): program, function block (FB) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (program organization unit (POU): program; function block (FB)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur program organization unit (POU): program, function block (FB) diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi program organization unit (POU): program, function block (FB) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus program organization unit (POU): program dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada program organization unit (POU): program, function block (FB), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data program organization unit (POU): program yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang program organization unit (POU): program, function block (FB) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada program organization unit (POU): program, function block (FB) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai dokumentasi kode (komentar, cross-reference)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil program organization unit (POU): program, function block (FB) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bukti dan data mengenai dokumentasi kode (komentar, cross-reference)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference); Penerapan dokumentasi kode (komentar, cross-reference) pada kasus nyata; Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference); Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai dokumentasi kode (komentar, cross-reference) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dokumentasi kode (komentar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung dokumentasi kode (komentar pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dokumentasi kode (komentar, cross-reference) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — dokumentasi kode (komentar; cross-reference) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dokumentasi kode (komentar, cross-reference) diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dokumentasi kode (komentar, cross-reference) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dokumentasi kode (komentar dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada dokumentasi kode (komentar, cross-reference), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dokumentasi kode (komentar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dokumentasi kode (komentar, cross-reference) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Ruang subbab berikutnya ("Penerapan dokumentasi kode (komentar, cross-reference) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dokumentasi kode (komentar, cross-reference) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Ke depan, hasilnya diteruskan ke "Penerapan dokumentasi kode (komentar, cross-reference) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dokumentasi kode (komentar, cross-reference) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan dokumentasi kode (komentar, cross-reference) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dokumentasi kode (komentar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan dokumentasi kode (komentar dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dokumentasi kode (komentar, cross-reference), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — dokumentasi kode (komentar; cross-reference) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dokumentasi kode (komentar, cross-reference).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai dokumentasi kode (komentar, cross-reference) yang memuat dokumentasi kode (komentar: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada dokumentasi kode (komentar, cross-reference) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dokumentasi kode (komentar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai dokumentasi kode (komentar, cross-reference) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada dokumentasi kode (komentar, cross-reference) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dokumentasi kode (komentar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok kegagalan model dokumentasi kode (komentar pada subbab ini</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dokumentasi kode (komentar, cross-reference), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — dokumentasi kode (komentar; cross-reference) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai dokumentasi kode (komentar, cross-reference), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dokumentasi kode (komentar, cross-reference).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai dokumentasi kode (komentar, cross-reference) yang memuat dokumentasi kode (komentar: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada dokumentasi kode (komentar, cross-reference) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dokumentasi kode (komentar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Ruang subbab sebelumnya ("Penerapan dokumentasi kode (komentar, cross-reference) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan dokumentasi kode (komentar, cross-reference) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Pada akhir subbab, pembaca sanggup membedakan dokumentasi kode (komentar dari cross-reference) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dokumentasi kode (komentar dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dokumentasi kode (komentar, cross-reference), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (dokumentasi kode (komentar; cross-reference)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai dokumentasi kode (komentar, cross-reference) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dokumentasi kode (komentar, cross-reference).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai dokumentasi kode (komentar, cross-reference) yang memuat dokumentasi kode (komentar: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada dokumentasi kode (komentar, cross-reference) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dokumentasi kode (komentar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai dokumentasi kode (komentar, cross-reference) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dokumentasi kode (komentar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang dokumentasi kode (komentar dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dokumentasi kode (komentar, cross-reference) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — dokumentasi kode (komentar; cross-reference) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dokumentasi kode (komentar, cross-reference) bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dokumentasi kode (komentar, cross-reference) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai dokumentasi kode (komentar, cross-reference) diambil kasus yang memuat dokumentasi kode (komentar, lalu dokumentasi kode (komentar, cross-reference) dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dokumentasi kode (komentar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dokumentasi kode (komentar, cross-reference) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai dokumentasi kode (komentar, cross-reference) dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Pada akhir subbab, pembaca sanggup membedakan dokumentasi kode (komentar dari cross-reference) dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dokumentasi kode (komentar, cross-reference) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (dokumentasi kode (komentar; cross-reference)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai dokumentasi kode (komentar, cross-reference) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dokumentasi kode (komentar, cross-reference) diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dokumentasi kode (komentar, cross-reference) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dokumentasi kode (komentar dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada dokumentasi kode (komentar, cross-reference), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dokumentasi kode (komentar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dokumentasi kode (komentar, cross-reference) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai dokumentasi kode (komentar, cross-reference) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang dokumentasi kode (komentar, cross-reference)") dan subbab berikutnya ("Sintesis sementara mengenai dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dokumentasi kode (komentar, cross-reference) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dokumentasi kode (komentar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai dokumentasi kode (komentar dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dokumentasi kode (komentar, cross-reference) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — dokumentasi kode (komentar; cross-reference) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dokumentasi kode (komentar, cross-reference) bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dokumentasi kode (komentar, cross-reference) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai dokumentasi kode (komentar, cross-reference) diambil kasus yang memuat dokumentasi kode (komentar, lalu dokumentasi kode (komentar, cross-reference) dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dokumentasi kode (komentar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dokumentasi kode (komentar, cross-reference) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai dokumentasi kode (komentar, cross-reference). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai dokumentasi kode (komentar, cross-reference) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai dokumentasi kode (komentar, cross-reference) dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui bukti, data, dan contoh pendukung kontrol versi dan backup proyek tingkat pengantar; Salah tafsir yang lazim mengenai kontrol versi dan backup proyek tingkat pengantar; Sejarah singkat pemahaman tentang kontrol versi dan backup proyek tingkat pengantar; Teknik pengukuran yang terkait dengan kontrol versi dan backup proyek tingkat pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung kontrol versi dan backup proyek tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontrol versi dan backup proyek tingkat pengantar secara tepat dalam rangkaian contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kontrol versi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kontrol versi pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kontrol versi dan backup proyek tingkat pengantar sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — kontrol versi; backup proyek tingkat pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kontrol versi dan backup proyek tingkat pengantar diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kontrol versi dan backup proyek tingkat pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kontrol versi dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada kontrol versi dan backup proyek tingkat pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kontrol versi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kontrol versi dan backup proyek tingkat pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai kontrol versi dan backup proyek tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kontrol versi dan backup proyek tingkat pengantar meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kontrol versi dan backup proyek tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kontrol versi dan backup proyek tingkat pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai kontrol versi dan backup proyek tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontrol versi dan backup proyek tingkat pengantar secara tepat dalam rangkaian contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kontrol versi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kontrol versi dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar</li>
    <li>Pokok backup proyek tingkat pengantar pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kontrol versi dan backup proyek tingkat pengantar dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — kontrol versi; backup proyek tingkat pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kontrol versi dan backup proyek tingkat pengantar bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kontrol versi dan backup proyek tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar diambil kasus yang memuat kontrol versi, lalu kontrol versi dan backup proyek tingkat pengantar dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kontrol versi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kontrol versi dan backup proyek tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kontrol versi dan backup proyek tingkat pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kontrol versi dan backup proyek tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kontrol versi dan backup proyek tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, kontrol versi dan backup proyek tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kontrol versi dan backup proyek tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kontrol versi dan backup proyek tingkat pengantar, kekeliruan khas pembaca adalah tertukar antara kontrol versi dan backup proyek tingkat pengantar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang kontrol versi dan backup proyek tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontrol versi dan backup proyek tingkat pengantar secara tepat dalam rangkaian contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kontrol versi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kontrol versi dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar</li>
    <li>Pokok backup proyek tingkat pengantar pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kontrol versi dan backup proyek tingkat pengantar, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (kontrol versi; backup proyek tingkat pengantar) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kontrol versi dan backup proyek tingkat pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kontrol versi dan backup proyek tingkat pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar yang memuat kontrol versi: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada kontrol versi dan backup proyek tingkat pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kontrol versi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kontrol versi dan backup proyek tingkat pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kontrol versi dan backup proyek tingkat pengantar") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kontrol versi dan backup proyek tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kontrol versi dan backup proyek tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, kontrol versi dan backup proyek tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kontrol versi dan backup proyek tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan kontrol versi dan backup proyek tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontrol versi dan backup proyek tingkat pengantar secara tepat dalam rangkaian contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kontrol versi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kontrol versi dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar</li>
    <li>Pokok backup proyek tingkat pengantar pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kontrol versi dan backup proyek tingkat pengantar, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — kontrol versi; backup proyek tingkat pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kontrol versi dan backup proyek tingkat pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kontrol versi dan backup proyek tingkat pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar yang memuat kontrol versi: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada kontrol versi dan backup proyek tingkat pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kontrol versi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kontrol versi dan backup proyek tingkat pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kontrol versi dan backup proyek tingkat pengantar") dan subbab berikutnya ("Sintesis sementara mengenai kontrol versi dan backup proyek tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kontrol versi dan backup proyek tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, kontrol versi dan backup proyek tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kontrol versi dan backup proyek tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kontrol versi dan backup proyek tingkat pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai kontrol versi dan backup proyek tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontrol versi dan backup proyek tingkat pengantar secara tepat dalam rangkaian contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Pada akhir subbab, pembaca sanggup membedakan kontrol versi dari backup proyek tingkat pengantar dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kontrol versi dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar</li>
    <li>Pokok backup proyek tingkat pengantar pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kontrol versi dan backup proyek tingkat pengantar dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — kontrol versi; backup proyek tingkat pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kontrol versi dan backup proyek tingkat pengantar bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kontrol versi dan backup proyek tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar diambil kasus yang memuat kontrol versi, lalu kontrol versi dan backup proyek tingkat pengantar dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kontrol versi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kontrol versi dan backup proyek tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kontrol versi dan backup proyek tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan kontrol versi dan backup proyek tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, kontrol versi dan backup proyek tingkat pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar untuk dipakai pada bab berikutnya, "Prinsip modularitas dan keterujian". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan kontrol versi dan backup proyek tingkat pengantar dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Prinsip modularitas dan keterujian</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar prinsip modularitas dan keterujian; Bukti, data, dan contoh pendukung prinsip modularitas dan keterujian; Batas keabsahan dan kegagalan model prinsip modularitas dan keterujian; Teknik pengukuran yang terkait dengan prinsip modularitas dan keterujian. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan prinsip modularitas dan keterujian sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar prinsip modularitas dan keterujian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prinsip modularitas dan keterujian secara tepat dalam rangkaian prinsip modularitas dan keterujian. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok prinsip modularitas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam prinsip modularitas dan keterujian</li>
    <li>Pokok hubungan dasar prinsip modularitas pada subbab ini</li>
    <li>Pokok keterujian pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: prinsip modularitas dan keterujian dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — prinsip modularitas; keterujian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam prinsip modularitas dan keterujian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada prinsip modularitas dan keterujian bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal prinsip modularitas dan keterujian dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi prinsip modularitas dan keterujian diambil kasus yang memuat prinsip modularitas, lalu prinsip modularitas dan keterujian dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data prinsip modularitas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga prinsip modularitas dan keterujian harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam prinsip modularitas dan keterujian. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung prinsip modularitas dan keterujian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, prinsip modularitas dan keterujian meletakkan bekal bagi seluruh rangkaian prinsip modularitas dan keterujian. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung prinsip modularitas dan keterujian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan prinsip modularitas dan keterujian dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada prinsip modularitas dan keterujian, kekeliruan khas pembaca adalah tertukar antara prinsip modularitas dan keterujian, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung prinsip modularitas dan keterujian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prinsip modularitas dan keterujian secara tepat dalam rangkaian prinsip modularitas dan keterujian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai prinsip modularitas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam prinsip modularitas dan keterujian</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung prinsip modularitas pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti prinsip modularitas dan keterujian sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — prinsip modularitas; keterujian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam prinsip modularitas dan keterujian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur prinsip modularitas dan keterujian diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi prinsip modularitas dan keterujian pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus prinsip modularitas dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada prinsip modularitas dan keterujian, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data prinsip modularitas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang prinsip modularitas dan keterujian dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam prinsip modularitas dan keterujian. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar prinsip modularitas dan keterujian") dan subbab berikutnya ("Batas keabsahan dan kegagalan model prinsip modularitas dan keterujian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar prinsip modularitas dan keterujian" sebagai bekal masuk; tanpa bekal itu, prinsip modularitas dan keterujian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model prinsip modularitas dan keterujian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil prinsip modularitas dan keterujian sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model prinsip modularitas dan keterujian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prinsip modularitas dan keterujian secara tepat dalam rangkaian prinsip modularitas dan keterujian. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai prinsip modularitas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam prinsip modularitas dan keterujian</li>
    <li>Pokok kegagalan model prinsip modularitas pada subbab ini</li>
    <li>Pokok keterujian pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prinsip modularitas dan keterujian, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — prinsip modularitas; keterujian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di prinsip modularitas dan keterujian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prinsip modularitas dan keterujian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prinsip modularitas dan keterujian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang prinsip modularitas dan keterujian yang memuat prinsip modularitas: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada prinsip modularitas dan keterujian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prinsip modularitas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prinsip modularitas dan keterujian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam prinsip modularitas dan keterujian. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung prinsip modularitas dan keterujian") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan prinsip modularitas dan keterujian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung prinsip modularitas dan keterujian" sebagai bekal masuk; tanpa bekal itu, prinsip modularitas dan keterujian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan prinsip modularitas dan keterujian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan prinsip modularitas dan keterujian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prinsip modularitas dan keterujian secara tepat dalam rangkaian prinsip modularitas dan keterujian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil prinsip modularitas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan prinsip modularitas dalam prinsip modularitas dan keterujian</li>
    <li>Pokok keterujian pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prinsip modularitas dan keterujian, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — prinsip modularitas; keterujian — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di prinsip modularitas dan keterujian, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prinsip modularitas dan keterujian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prinsip modularitas dan keterujian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang prinsip modularitas dan keterujian yang memuat prinsip modularitas: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada prinsip modularitas dan keterujian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prinsip modularitas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prinsip modularitas dan keterujian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam prinsip modularitas dan keterujian. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model prinsip modularitas dan keterujian") dan subbab berikutnya ("Sintesis sementara mengenai prinsip modularitas dan keterujian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model prinsip modularitas dan keterujian" sebagai bekal masuk; tanpa bekal itu, prinsip modularitas dan keterujian kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai prinsip modularitas dan keterujian", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada prinsip modularitas dan keterujian ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (HMI menampilkan proses dan alarm; historian menyimpan data historis); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai prinsip modularitas dan keterujian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan prinsip modularitas dan keterujian secara tepat dalam rangkaian prinsip modularitas dan keterujian. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil prinsip modularitas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai prinsip modularitas dalam prinsip modularitas dan keterujian</li>
    <li>Pokok keterujian pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah prinsip modularitas dan keterujian, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Istilah penyusunnya — prinsip modularitas; keterujian — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam prinsip modularitas dan keterujian. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks prinsip modularitas dan keterujian.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada prinsip modularitas dan keterujian, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang prinsip modularitas dan keterujian yang memuat prinsip modularitas: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada prinsip modularitas dan keterujian baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada prinsip modularitas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada prinsip modularitas dan keterujian, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam prinsip modularitas dan keterujian. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan prinsip modularitas dan keterujian") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan prinsip modularitas dan keterujian" sebagai bekal masuk; tanpa bekal itu, prinsip modularitas dan keterujian kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal prinsip modularitas dan keterujian untuk dipakai pada bab berikutnya, "Pendalaman: program organization unit (POU): program, function block (FB)". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pendalaman: program organization unit (POU): program, function block (FB)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB); Penerapan program organization unit (POU): program, function block (FB) pada kasus nyata; Batas keabsahan dan kegagalan model program organization unit (POU): program, function block (FB); Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: program organization unit (POU): program, function block (FB) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian pendalaman: program organization unit (POU): program, function block (FB). Pada akhir subbab, pembaca sanggup membedakan program organization unit (POU): program dari function block (FB) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: program organization unit (POU): program, function block (FB).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: program organization unit (POU): program, function block (FB)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung program organization unit (POU): program pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti program organization unit (POU): program, function block (FB) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — program organization unit (POU): program; function block (FB) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: program organization unit (POU): program, function block (FB). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur program organization unit (POU): program, function block (FB) diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi program organization unit (POU): program, function block (FB) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus program organization unit (POU): program dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada program organization unit (POU): program, function block (FB), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data program organization unit (POU): program yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang program organization unit (POU): program, function block (FB) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: program organization unit (POU): program, function block (FB) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan program organization unit (POU): program, function block (FB) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, program organization unit (POU): program, function block (FB) meletakkan bekal bagi seluruh rangkaian pendalaman: program organization unit (POU): program, function block (FB). Ke depan, hasilnya diteruskan ke "Penerapan program organization unit (POU): program, function block (FB) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil program organization unit (POU): program, function block (FB) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan program organization unit (POU): program, function block (FB) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian pendalaman: program organization unit (POU): program, function block (FB). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai program organization unit (POU): program — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan program organization unit (POU): program dalam pendalaman: program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: program organization unit (POU): program, function block (FB) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — program organization unit (POU): program; function block (FB) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: program organization unit (POU): program, function block (FB). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada program organization unit (POU): program, function block (FB) bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal program organization unit (POU): program, function block (FB) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: program organization unit (POU): program, function block (FB) diambil kasus yang memuat program organization unit (POU): program, lalu program organization unit (POU): program, function block (FB) dikerjakan mengikuti pakem interlock dan relai keselamatan terpisah dari logika proses biasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program organization unit (POU): program dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga program organization unit (POU): program, function block (FB) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: program organization unit (POU): program, function block (FB) dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada program organization unit (POU): program, function block (FB), kekeliruan khas pembaca adalah tertukar antara program organization unit (POU): program dan function block (FB), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian pendalaman: program organization unit (POU): program, function block (FB). Pada akhir subbab, pembaca sanggup membedakan program organization unit (POU): program dari function block (FB) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: program organization unit (POU): program, function block (FB).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: program organization unit (POU): program, function block (FB)</li>
    <li>Pokok kegagalan model program organization unit (POU): program pada subbab ini</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: program organization unit (POU): program, function block (FB) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — program organization unit (POU): program; function block (FB) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: program organization unit (POU): program, function block (FB). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada program organization unit (POU): program, function block (FB) bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal program organization unit (POU): program, function block (FB) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: program organization unit (POU): program, function block (FB) diambil kasus yang memuat program organization unit (POU): program, lalu program organization unit (POU): program, function block (FB) dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program organization unit (POU): program dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga program organization unit (POU): program, function block (FB) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Penerapan program organization unit (POU): program, function block (FB) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan program organization unit (POU): program, function block (FB) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: program organization unit (POU): program, function block (FB) dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian pendalaman: program organization unit (POU): program, function block (FB). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok program organization unit (POU): program tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai program organization unit (POU): program dalam pendalaman: program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: program organization unit (POU): program, function block (FB) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — program organization unit (POU): program; function block (FB) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: program organization unit (POU): program, function block (FB). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada program organization unit (POU): program, function block (FB) bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal program organization unit (POU): program, function block (FB) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: program organization unit (POU): program, function block (FB) diambil kasus yang memuat program organization unit (POU): program, lalu program organization unit (POU): program, function block (FB) dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program organization unit (POU): program dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga program organization unit (POU): program, function block (FB) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model program organization unit (POU): program, function block (FB)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: program organization unit (POU): program, function block (FB) dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada program organization unit (POU): program, function block (FB), kekeliruan khas pembaca adalah tertukar antara program organization unit (POU): program dan function block (FB), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian pendalaman: program organization unit (POU): program, function block (FB). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai program organization unit (POU): program — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan program organization unit (POU): program dalam pendalaman: program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti program organization unit (POU): program, function block (FB) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — program organization unit (POU): program; function block (FB) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: program organization unit (POU): program, function block (FB), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur program organization unit (POU): program, function block (FB) diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi program organization unit (POU): program, function block (FB) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus program organization unit (POU): program dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada program organization unit (POU): program, function block (FB), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data program organization unit (POU): program yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang program organization unit (POU): program, function block (FB) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: program organization unit (POU): program, function block (FB) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang program organization unit (POU): program, function block (FB)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil program organization unit (POU): program, function block (FB) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada program organization unit (POU): program, function block (FB) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: program organization unit (POU): program, function block (FB). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Batas keabsahan uraian tentang program organization unit (POU): program, function block (FB)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar program organization unit (POU): program, function block (FB); Mekanisme program organization unit (POU): program, function block (FB) langkah demi langkah; Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB); Pertanyaan terbuka terkait program organization unit (POU): program, function block (FB). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok program organization unit (POU): program tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB)</li>
    <li>Pokok hubungan dasar program organization unit (POU): program pada subbab ini</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti program organization unit (POU): program, function block (FB) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Istilah penyusunnya — program organization unit (POU): program; function block (FB) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur program organization unit (POU): program, function block (FB) diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi program organization unit (POU): program, function block (FB) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus program organization unit (POU): program dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada program organization unit (POU): program, function block (FB), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data program organization unit (POU): program yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang program organization unit (POU): program, function block (FB) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme program organization unit (POU): program, function block (FB) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, program organization unit (POU): program, function block (FB) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Ke depan, hasilnya diteruskan ke "Mekanisme program organization unit (POU): program, function block (FB) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil program organization unit (POU): program, function block (FB) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada program organization unit (POU): program, function block (FB) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme program organization unit (POU): program, function block (FB) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Pada akhir subbab, pembaca sanggup membedakan program organization unit (POU): program dari function block (FB) dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme program organization unit (POU): program dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah program organization unit (POU): program, function block (FB), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — program organization unit (POU): program; function block (FB) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks program organization unit (POU): program, function block (FB).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada program organization unit (POU): program, function block (FB), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) yang memuat program organization unit (POU): program: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada program organization unit (POU): program, function block (FB) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program organization unit (POU): program diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada program organization unit (POU): program, function block (FB), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar program organization unit (POU): program, function block (FB)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada program organization unit (POU): program, function block (FB) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok program organization unit (POU): program tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai program organization unit (POU): program dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti program organization unit (POU): program, function block (FB) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — program organization unit (POU): program; function block (FB) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur program organization unit (POU): program, function block (FB) diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi program organization unit (POU): program, function block (FB) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus program organization unit (POU): program dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada program organization unit (POU): program, function block (FB), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data program organization unit (POU): program yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang program organization unit (POU): program, function block (FB) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Mekanisme program organization unit (POU): program, function block (FB) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme program organization unit (POU): program, function block (FB) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil program organization unit (POU): program, function block (FB) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada program organization unit (POU): program, function block (FB) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Pada akhir subbab, pembaca sanggup membedakan program organization unit (POU): program dari function block (FB) dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait program organization unit (POU): program dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: program organization unit (POU): program, function block (FB) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — program organization unit (POU): program; function block (FB) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada program organization unit (POU): program, function block (FB) bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal program organization unit (POU): program, function block (FB) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) diambil kasus yang memuat program organization unit (POU): program, lalu program organization unit (POU): program, function block (FB) dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program organization unit (POU): program dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga program organization unit (POU): program, function block (FB) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok program organization unit (POU): program tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam program organization unit (POU): program dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: program organization unit (POU): program, function block (FB) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (program organization unit (POU): program; function block (FB)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada program organization unit (POU): program, function block (FB) bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal program organization unit (POU): program, function block (FB) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) diambil kasus yang memuat program organization unit (POU): program, lalu program organization unit (POU): program, function block (FB) dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program organization unit (POU): program dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga program organization unit (POU): program, function block (FB) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait program organization unit (POU): program, function block (FB)") dan subbab berikutnya ("Sintesis sementara mengenai program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai program organization unit (POU): program — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai program organization unit (POU): program dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB)</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: program organization unit (POU): program, function block (FB) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — program organization unit (POU): program; function block (FB) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada program organization unit (POU): program, function block (FB) bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal program organization unit (POU): program, function block (FB) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) diambil kasus yang memuat program organization unit (POU): program, lalu program organization unit (POU): program, function block (FB) dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program organization unit (POU): program dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga program organization unit (POU): program, function block (FB) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang program organization unit (POU): program, function block (FB). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) untuk dipakai pada bab berikutnya, "Mekanisme di balik terstruktur data (UDT/DUT)". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang program organization unit (POU): program, function block (FB) dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Mekanisme di balik terstruktur data (UDT/DUT)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian terstruktur data (UDT/DUT) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar terstruktur data (UDT/DUT); Batas keabsahan dan kegagalan model terstruktur data (UDT/DUT); Sejarah singkat pemahaman tentang terstruktur data (UDT/DUT). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik terstruktur data (UDT/DUT) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian terstruktur data (UDT/DUT) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan terstruktur data (UDT/DUT) secara tepat dalam rangkaian mekanisme di balik terstruktur data (UDT/DUT). Pada akhir subbab, pembaca sanggup membedakan terstruktur data (UDT/DUT) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik terstruktur data (UDT/DUT).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian terstruktur data (UDT/DUT) dalam mekanisme di balik terstruktur data (UDT/DUT)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah terstruktur data (UDT/DUT), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — terstruktur data (UDT/DUT) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik terstruktur data (UDT/DUT). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks terstruktur data (UDT/DUT).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada terstruktur data (UDT/DUT), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik terstruktur data (UDT/DUT) yang memuat terstruktur data (UDT/DUT): diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada terstruktur data (UDT/DUT) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada terstruktur data (UDT/DUT) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada terstruktur data (UDT/DUT), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik terstruktur data (UDT/DUT) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar terstruktur data (UDT/DUT)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, terstruktur data (UDT/DUT) meletakkan bekal bagi seluruh rangkaian mekanisme di balik terstruktur data (UDT/DUT). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar terstruktur data (UDT/DUT)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar terstruktur data (UDT/DUT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan terstruktur data (UDT/DUT) secara tepat dalam rangkaian mekanisme di balik terstruktur data (UDT/DUT). Pada akhir subbab, pembaca sanggup membedakan terstruktur data (UDT/DUT) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik terstruktur data (UDT/DUT).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik terstruktur data (UDT/DUT)</li>
    <li>Pokok hubungan dasar terstruktur data (UDT/DUT) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti terstruktur data (UDT/DUT) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — terstruktur data (UDT/DUT) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik terstruktur data (UDT/DUT), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur terstruktur data (UDT/DUT) diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi terstruktur data (UDT/DUT) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus terstruktur data (UDT/DUT) dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada terstruktur data (UDT/DUT), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data terstruktur data (UDT/DUT) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang terstruktur data (UDT/DUT) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik terstruktur data (UDT/DUT). Ruang subbab sebelumnya ("Pengertian terstruktur data (UDT/DUT) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model terstruktur data (UDT/DUT)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian terstruktur data (UDT/DUT) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, terstruktur data (UDT/DUT) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model terstruktur data (UDT/DUT)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil terstruktur data (UDT/DUT) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada terstruktur data (UDT/DUT) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik terstruktur data (UDT/DUT). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model terstruktur data (UDT/DUT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan terstruktur data (UDT/DUT) secara tepat dalam rangkaian mekanisme di balik terstruktur data (UDT/DUT). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil terstruktur data (UDT/DUT) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik terstruktur data (UDT/DUT)</li>
    <li>Pokok kegagalan model terstruktur data (UDT/DUT) pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah terstruktur data (UDT/DUT), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (terstruktur data (UDT/DUT)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik terstruktur data (UDT/DUT) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks terstruktur data (UDT/DUT).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada terstruktur data (UDT/DUT), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik terstruktur data (UDT/DUT) yang memuat terstruktur data (UDT/DUT): diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada terstruktur data (UDT/DUT) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada terstruktur data (UDT/DUT) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada terstruktur data (UDT/DUT), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik terstruktur data (UDT/DUT). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar terstruktur data (UDT/DUT)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang terstruktur data (UDT/DUT)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar terstruktur data (UDT/DUT)" sebagai bekal masuk; tanpa bekal itu, terstruktur data (UDT/DUT) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang terstruktur data (UDT/DUT)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang terstruktur data (UDT/DUT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan terstruktur data (UDT/DUT) secara tepat dalam rangkaian mekanisme di balik terstruktur data (UDT/DUT). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai terstruktur data (UDT/DUT) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang terstruktur data (UDT/DUT) dalam mekanisme di balik terstruktur data (UDT/DUT)</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah terstruktur data (UDT/DUT), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — terstruktur data (UDT/DUT) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik terstruktur data (UDT/DUT), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks terstruktur data (UDT/DUT).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada terstruktur data (UDT/DUT), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik terstruktur data (UDT/DUT) yang memuat terstruktur data (UDT/DUT): diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada terstruktur data (UDT/DUT) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada terstruktur data (UDT/DUT) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada terstruktur data (UDT/DUT), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik terstruktur data (UDT/DUT). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model terstruktur data (UDT/DUT)") dan subbab berikutnya ("Sintesis sementara mengenai terstruktur data (UDT/DUT)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model terstruktur data (UDT/DUT)" sebagai bekal masuk; tanpa bekal itu, terstruktur data (UDT/DUT) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai terstruktur data (UDT/DUT)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai terstruktur data (UDT/DUT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan terstruktur data (UDT/DUT) secara tepat dalam rangkaian mekanisme di balik terstruktur data (UDT/DUT). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok terstruktur data (UDT/DUT) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai terstruktur data (UDT/DUT) dalam mekanisme di balik terstruktur data (UDT/DUT)</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah terstruktur data (UDT/DUT), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — terstruktur data (UDT/DUT) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik terstruktur data (UDT/DUT). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks terstruktur data (UDT/DUT).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada terstruktur data (UDT/DUT), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik terstruktur data (UDT/DUT) yang memuat terstruktur data (UDT/DUT): diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada terstruktur data (UDT/DUT) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada terstruktur data (UDT/DUT) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada terstruktur data (UDT/DUT), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik terstruktur data (UDT/DUT). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang terstruktur data (UDT/DUT)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang terstruktur data (UDT/DUT)" sebagai bekal masuk; tanpa bekal itu, terstruktur data (UDT/DUT) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik terstruktur data (UDT/DUT) untuk dipakai pada bab berikutnya, "Pendalaman: task dan prioritas". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pendalaman: task dan prioritas</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian task dan prioritas dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar task dan prioritas; Mekanisme task dan prioritas langkah demi langkah; Pertanyaan terbuka terkait task dan prioritas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: task dan prioritas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian task dan prioritas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian pendalaman: task dan prioritas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil task dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian task dalam pendalaman: task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti task dan prioritas sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (task; prioritas) diurai lebih dulu, sebab kekeliruan pada pendalaman: task dan prioritas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur task dan prioritas diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi task dan prioritas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus task dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada task dan prioritas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data task yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang task dan prioritas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: task dan prioritas. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, task dan prioritas meletakkan bekal bagi seluruh rangkaian pendalaman: task dan prioritas. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil task dan prioritas sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian pendalaman: task dan prioritas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok task tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: task dan prioritas</li>
    <li>Pokok hubungan dasar task pada subbab ini</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti task dan prioritas sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (task; prioritas) diurai lebih dulu, sebab kekeliruan pada pendalaman: task dan prioritas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur task dan prioritas diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi task dan prioritas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus task dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada task dan prioritas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data task yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang task dan prioritas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: task dan prioritas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian task dan prioritas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme task dan prioritas langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian task dan prioritas dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme task dan prioritas langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil task dan prioritas sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada task dan prioritas rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: task dan prioritas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem siklus scan PLC: baca input, eksekusi logika, tulis output, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme task dan prioritas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian pendalaman: task dan prioritas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil task dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme task dalam pendalaman: task dan prioritas</li>
    <li>Pokok prioritas langkah demi langkah pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: task dan prioritas dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — task; prioritas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: task dan prioritas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada task dan prioritas bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal task dan prioritas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: task dan prioritas diambil kasus yang memuat task, lalu task dan prioritas dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data task dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga task dan prioritas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: task dan prioritas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar task dan prioritas") dan subbab berikutnya ("Pertanyaan terbuka terkait task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar task dan prioritas" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: task dan prioritas dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada task dan prioritas, kekeliruan khas pembaca adalah tertukar antara task dan prioritas, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian pendalaman: task dan prioritas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil task dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait task dalam pendalaman: task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: task dan prioritas dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — task; prioritas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: task dan prioritas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada task dan prioritas bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal task dan prioritas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: task dan prioritas diambil kasus yang memuat task, lalu task dan prioritas dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data task dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga task dan prioritas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: task dan prioritas. Ruang subbab sebelumnya ("Mekanisme task dan prioritas langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme task dan prioritas langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: task dan prioritas dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian pendalaman: task dan prioritas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil task dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang task dalam pendalaman: task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: task dan prioritas dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — task; prioritas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: task dan prioritas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada task dan prioritas bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal task dan prioritas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: task dan prioritas diambil kasus yang memuat task, lalu task dan prioritas dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data task dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga task dan prioritas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: task dan prioritas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait task dan prioritas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait task dan prioritas" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: task dan prioritas dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian pendalaman: task dan prioritas. Pada akhir subbab, pembaca sanggup membedakan task dari prioritas dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: task dan prioritas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan task dalam pendalaman: task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah task dan prioritas, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — task; prioritas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: task dan prioritas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks task dan prioritas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada task dan prioritas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: task dan prioritas yang memuat task: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada task dan prioritas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada task diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada task dan prioritas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: task dan prioritas. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang task dan prioritas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang task dan prioritas" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada task dan prioritas ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian pendalaman: task dan prioritas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok task tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam task dalam pendalaman: task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: task dan prioritas dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (task; prioritas) diurai lebih dulu, sebab kekeliruan pada pendalaman: task dan prioritas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada task dan prioritas bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal task dan prioritas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: task dan prioritas diambil kasus yang memuat task, lalu task dan prioritas dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data task dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga task dan prioritas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: task dan prioritas. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan task dan prioritas" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: task dan prioritas untuk dipakai pada bab berikutnya, "Terstruktur data (UDT/DUT)". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pendalaman: task dan prioritas dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Terstruktur data (UDT/DUT)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian terstruktur data (UDT/DUT) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung terstruktur data (UDT/DUT); Penerapan terstruktur data (UDT/DUT) pada kasus nyata; Batas keabsahan dan kegagalan model terstruktur data (UDT/DUT). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan terstruktur data (UDT/DUT) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian terstruktur data (UDT/DUT) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan terstruktur data (UDT/DUT) secara tepat dalam rangkaian terstruktur data (UDT/DUT). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok terstruktur data (UDT/DUT) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian terstruktur data (UDT/DUT) dalam terstruktur data (UDT/DUT)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah terstruktur data (UDT/DUT), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — terstruktur data (UDT/DUT) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam terstruktur data (UDT/DUT). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks terstruktur data (UDT/DUT).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada terstruktur data (UDT/DUT), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang terstruktur data (UDT/DUT) yang memuat terstruktur data (UDT/DUT): diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada terstruktur data (UDT/DUT) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada terstruktur data (UDT/DUT) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada terstruktur data (UDT/DUT), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini terstruktur data (UDT/DUT) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung terstruktur data (UDT/DUT)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, terstruktur data (UDT/DUT) meletakkan bekal bagi seluruh rangkaian terstruktur data (UDT/DUT). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung terstruktur data (UDT/DUT)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung terstruktur data (UDT/DUT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan terstruktur data (UDT/DUT) secara tepat dalam rangkaian terstruktur data (UDT/DUT). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil terstruktur data (UDT/DUT) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam terstruktur data (UDT/DUT)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung terstruktur data (UDT/DUT) pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti terstruktur data (UDT/DUT) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (terstruktur data (UDT/DUT)) diurai lebih dulu, sebab kekeliruan pada terstruktur data (UDT/DUT) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur terstruktur data (UDT/DUT) diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi terstruktur data (UDT/DUT) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus terstruktur data (UDT/DUT) dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada terstruktur data (UDT/DUT), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data terstruktur data (UDT/DUT) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang terstruktur data (UDT/DUT) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini terstruktur data (UDT/DUT) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian terstruktur data (UDT/DUT) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan terstruktur data (UDT/DUT) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian terstruktur data (UDT/DUT) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, terstruktur data (UDT/DUT) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan terstruktur data (UDT/DUT) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil terstruktur data (UDT/DUT) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan terstruktur data (UDT/DUT) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan terstruktur data (UDT/DUT) secara tepat dalam rangkaian terstruktur data (UDT/DUT). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai terstruktur data (UDT/DUT) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan terstruktur data (UDT/DUT) pada kasus nyata dalam terstruktur data (UDT/DUT)</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah terstruktur data (UDT/DUT), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (terstruktur data (UDT/DUT)) diurai lebih dulu, sebab kekeliruan pada terstruktur data (UDT/DUT) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks terstruktur data (UDT/DUT).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada terstruktur data (UDT/DUT), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang terstruktur data (UDT/DUT) yang memuat terstruktur data (UDT/DUT): diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada terstruktur data (UDT/DUT) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada terstruktur data (UDT/DUT) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada terstruktur data (UDT/DUT), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam terstruktur data (UDT/DUT). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung terstruktur data (UDT/DUT)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model terstruktur data (UDT/DUT)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung terstruktur data (UDT/DUT)" sebagai bekal masuk; tanpa bekal itu, terstruktur data (UDT/DUT) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model terstruktur data (UDT/DUT)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada terstruktur data (UDT/DUT) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (HMI menampilkan proses dan alarm; historian menyimpan data historis); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model terstruktur data (UDT/DUT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan terstruktur data (UDT/DUT) secara tepat dalam rangkaian terstruktur data (UDT/DUT). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil terstruktur data (UDT/DUT) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam terstruktur data (UDT/DUT)</li>
    <li>Pokok kegagalan model terstruktur data (UDT/DUT) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti terstruktur data (UDT/DUT) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — terstruktur data (UDT/DUT) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam terstruktur data (UDT/DUT). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur terstruktur data (UDT/DUT) diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi terstruktur data (UDT/DUT) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus terstruktur data (UDT/DUT) dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada terstruktur data (UDT/DUT), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data terstruktur data (UDT/DUT) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang terstruktur data (UDT/DUT) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam terstruktur data (UDT/DUT). Ruang subbab sebelumnya ("Penerapan terstruktur data (UDT/DUT) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai terstruktur data (UDT/DUT)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan terstruktur data (UDT/DUT) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, terstruktur data (UDT/DUT) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai terstruktur data (UDT/DUT)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil terstruktur data (UDT/DUT) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai terstruktur data (UDT/DUT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan terstruktur data (UDT/DUT) secara tepat dalam rangkaian terstruktur data (UDT/DUT). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai terstruktur data (UDT/DUT) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai terstruktur data (UDT/DUT) dalam terstruktur data (UDT/DUT)</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: terstruktur data (UDT/DUT) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — terstruktur data (UDT/DUT) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam terstruktur data (UDT/DUT). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada terstruktur data (UDT/DUT) bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal terstruktur data (UDT/DUT) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi terstruktur data (UDT/DUT) diambil kasus yang memuat terstruktur data (UDT/DUT), lalu terstruktur data (UDT/DUT) dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data terstruktur data (UDT/DUT) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga terstruktur data (UDT/DUT) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini terstruktur data (UDT/DUT) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model terstruktur data (UDT/DUT)") dan subbab berikutnya ("Pertanyaan terbuka terkait terstruktur data (UDT/DUT)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model terstruktur data (UDT/DUT)" sebagai bekal masuk; tanpa bekal itu, terstruktur data (UDT/DUT) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait terstruktur data (UDT/DUT)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan terstruktur data (UDT/DUT) dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada terstruktur data (UDT/DUT), kekeliruan khas pembaca adalah tertukar antara terstruktur data (UDT/DUT) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait terstruktur data (UDT/DUT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan terstruktur data (UDT/DUT) secara tepat dalam rangkaian terstruktur data (UDT/DUT). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai terstruktur data (UDT/DUT) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait terstruktur data (UDT/DUT) dalam terstruktur data (UDT/DUT)</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti terstruktur data (UDT/DUT) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — terstruktur data (UDT/DUT) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam terstruktur data (UDT/DUT). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur terstruktur data (UDT/DUT) diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi terstruktur data (UDT/DUT) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus terstruktur data (UDT/DUT) dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada terstruktur data (UDT/DUT), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data terstruktur data (UDT/DUT) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang terstruktur data (UDT/DUT) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam terstruktur data (UDT/DUT). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai terstruktur data (UDT/DUT)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan terstruktur data (UDT/DUT)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai terstruktur data (UDT/DUT)" sebagai bekal masuk; tanpa bekal itu, terstruktur data (UDT/DUT) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan terstruktur data (UDT/DUT)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil terstruktur data (UDT/DUT) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan terstruktur data (UDT/DUT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan terstruktur data (UDT/DUT) secara tepat dalam rangkaian terstruktur data (UDT/DUT). Pada akhir subbab, pembaca sanggup membedakan terstruktur data (UDT/DUT) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam terstruktur data (UDT/DUT).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan terstruktur data (UDT/DUT) dalam terstruktur data (UDT/DUT)</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti terstruktur data (UDT/DUT) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (terstruktur data (UDT/DUT)) diurai lebih dulu, sebab kekeliruan pada terstruktur data (UDT/DUT) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur terstruktur data (UDT/DUT) diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi terstruktur data (UDT/DUT) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus terstruktur data (UDT/DUT) dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada terstruktur data (UDT/DUT), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data terstruktur data (UDT/DUT) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang terstruktur data (UDT/DUT) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini terstruktur data (UDT/DUT) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait terstruktur data (UDT/DUT)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait terstruktur data (UDT/DUT)" sebagai bekal masuk; tanpa bekal itu, terstruktur data (UDT/DUT) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal terstruktur data (UDT/DUT) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil terstruktur data (UDT/DUT) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada terstruktur data (UDT/DUT) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam terstruktur data (UDT/DUT). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar dokumentasi kode (komentar, cross-reference); Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference); Penerapan dokumentasi kode (komentar, cross-reference) pada kasus nyata; Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dokumentasi kode (komentar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok hubungan dasar dokumentasi kode (komentar pada subbab ini</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dokumentasi kode (komentar, cross-reference) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (dokumentasi kode (komentar; cross-reference)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dokumentasi kode (komentar, cross-reference) bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dokumentasi kode (komentar, cross-reference) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference) diambil kasus yang memuat dokumentasi kode (komentar, lalu dokumentasi kode (komentar, cross-reference) dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dokumentasi kode (komentar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dokumentasi kode (komentar, cross-reference) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dokumentasi kode (komentar, cross-reference) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference) dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada dokumentasi kode (komentar, cross-reference), kekeliruan khas pembaca adalah tertukar antara dokumentasi kode (komentar dan cross-reference), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dokumentasi kode (komentar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung dokumentasi kode (komentar pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dokumentasi kode (komentar, cross-reference) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — dokumentasi kode (komentar; cross-reference) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dokumentasi kode (komentar, cross-reference) bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dokumentasi kode (komentar, cross-reference) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference) diambil kasus yang memuat dokumentasi kode (komentar, lalu dokumentasi kode (komentar, cross-reference) dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dokumentasi kode (komentar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dokumentasi kode (komentar, cross-reference) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar dokumentasi kode (komentar, cross-reference)") dan subbab berikutnya ("Penerapan dokumentasi kode (komentar, cross-reference) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan dokumentasi kode (komentar, cross-reference) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference) dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan dokumentasi kode (komentar, cross-reference) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dokumentasi kode (komentar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan dokumentasi kode (komentar dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dokumentasi kode (komentar, cross-reference) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — dokumentasi kode (komentar; cross-reference) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dokumentasi kode (komentar, cross-reference) diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dokumentasi kode (komentar, cross-reference) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dokumentasi kode (komentar dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada dokumentasi kode (komentar, cross-reference), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dokumentasi kode (komentar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dokumentasi kode (komentar, cross-reference) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dokumentasi kode (komentar, cross-reference) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada dokumentasi kode (komentar, cross-reference) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem siklus scan PLC: baca input, eksekusi logika, tulis output, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dokumentasi kode (komentar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok kegagalan model dokumentasi kode (komentar pada subbab ini</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dokumentasi kode (komentar, cross-reference) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (dokumentasi kode (komentar; cross-reference)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dokumentasi kode (komentar, cross-reference) diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dokumentasi kode (komentar, cross-reference) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dokumentasi kode (komentar dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada dokumentasi kode (komentar, cross-reference), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dokumentasi kode (komentar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dokumentasi kode (komentar, cross-reference) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Ruang subbab sebelumnya ("Penerapan dokumentasi kode (komentar, cross-reference) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan dokumentasi kode (komentar, cross-reference) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dokumentasi kode (komentar, cross-reference) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dokumentasi kode (komentar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dokumentasi kode (komentar dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dokumentasi kode (komentar, cross-reference), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — dokumentasi kode (komentar; cross-reference) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dokumentasi kode (komentar, cross-reference).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference) yang memuat dokumentasi kode (komentar: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada dokumentasi kode (komentar, cross-reference) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dokumentasi kode (komentar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Pada akhir subbab, pembaca sanggup membedakan dokumentasi kode (komentar dari cross-reference) dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dokumentasi kode (komentar, cross-reference), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — dokumentasi kode (komentar; cross-reference) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dokumentasi kode (komentar, cross-reference).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference) yang memuat dokumentasi kode (komentar: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada dokumentasi kode (komentar, cross-reference) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dokumentasi kode (komentar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami dokumentasi kode (komentar, cross-reference) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian kontrol versi dan backup proyek tingkat pengantar dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung kontrol versi dan backup proyek tingkat pengantar; Penerapan kontrol versi dan backup proyek tingkat pengantar pada kasus nyata; Salah tafsir yang lazim mengenai kontrol versi dan backup proyek tingkat pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kontrol versi dan backup proyek tingkat pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontrol versi dan backup proyek tingkat pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kontrol versi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kontrol versi dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar</li>
    <li>Pokok backup proyek tingkat pengantar pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kontrol versi dan backup proyek tingkat pengantar sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — kontrol versi; backup proyek tingkat pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kontrol versi dan backup proyek tingkat pengantar diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kontrol versi dan backup proyek tingkat pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kontrol versi dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada kontrol versi dan backup proyek tingkat pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kontrol versi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kontrol versi dan backup proyek tingkat pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kontrol versi dan backup proyek tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kontrol versi dan backup proyek tingkat pengantar meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kontrol versi dan backup proyek tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kontrol versi dan backup proyek tingkat pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kontrol versi dan backup proyek tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontrol versi dan backup proyek tingkat pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kontrol versi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kontrol versi pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kontrol versi dan backup proyek tingkat pengantar dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (kontrol versi; backup proyek tingkat pengantar) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kontrol versi dan backup proyek tingkat pengantar bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kontrol versi dan backup proyek tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar diambil kasus yang memuat kontrol versi, lalu kontrol versi dan backup proyek tingkat pengantar dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kontrol versi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kontrol versi dan backup proyek tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Ruang subbab sebelumnya ("Pengertian kontrol versi dan backup proyek tingkat pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan kontrol versi dan backup proyek tingkat pengantar pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kontrol versi dan backup proyek tingkat pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kontrol versi dan backup proyek tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kontrol versi dan backup proyek tingkat pengantar pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan kontrol versi dan backup proyek tingkat pengantar pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontrol versi dan backup proyek tingkat pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kontrol versi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kontrol versi dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar</li>
    <li>Pokok backup proyek tingkat pengantar pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kontrol versi dan backup proyek tingkat pengantar dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (kontrol versi; backup proyek tingkat pengantar) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kontrol versi dan backup proyek tingkat pengantar bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kontrol versi dan backup proyek tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar diambil kasus yang memuat kontrol versi, lalu kontrol versi dan backup proyek tingkat pengantar dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kontrol versi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kontrol versi dan backup proyek tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kontrol versi dan backup proyek tingkat pengantar") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kontrol versi dan backup proyek tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kontrol versi dan backup proyek tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, kontrol versi dan backup proyek tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kontrol versi dan backup proyek tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kontrol versi dan backup proyek tingkat pengantar, kekeliruan khas pembaca adalah tertukar antara kontrol versi dan backup proyek tingkat pengantar, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai kontrol versi dan backup proyek tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontrol versi dan backup proyek tingkat pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kontrol versi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kontrol versi dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar</li>
    <li>Pokok backup proyek tingkat pengantar pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kontrol versi dan backup proyek tingkat pengantar, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (kontrol versi; backup proyek tingkat pengantar) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kontrol versi dan backup proyek tingkat pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kontrol versi dan backup proyek tingkat pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar yang memuat kontrol versi: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada kontrol versi dan backup proyek tingkat pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kontrol versi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kontrol versi dan backup proyek tingkat pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan kontrol versi dan backup proyek tingkat pengantar pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait kontrol versi dan backup proyek tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kontrol versi dan backup proyek tingkat pengantar pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kontrol versi dan backup proyek tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kontrol versi dan backup proyek tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kontrol versi dan backup proyek tingkat pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (interlock dan relai keselamatan terpisah dari logika proses biasa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait kontrol versi dan backup proyek tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontrol versi dan backup proyek tingkat pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Pada akhir subbab, pembaca sanggup membedakan kontrol versi dari backup proyek tingkat pengantar dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kontrol versi dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar</li>
    <li>Pokok backup proyek tingkat pengantar pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kontrol versi dan backup proyek tingkat pengantar sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Istilah penyusunnya — kontrol versi; backup proyek tingkat pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kontrol versi dan backup proyek tingkat pengantar diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kontrol versi dan backup proyek tingkat pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kontrol versi dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada kontrol versi dan backup proyek tingkat pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kontrol versi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kontrol versi dan backup proyek tingkat pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kontrol versi dan backup proyek tingkat pengantar") dan subbab berikutnya ("Sintesis sementara mengenai kontrol versi dan backup proyek tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kontrol versi dan backup proyek tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, kontrol versi dan backup proyek tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kontrol versi dan backup proyek tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kontrol versi dan backup proyek tingkat pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai kontrol versi dan backup proyek tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kontrol versi dan backup proyek tingkat pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kontrol versi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kontrol versi dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar</li>
    <li>Pokok backup proyek tingkat pengantar pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kontrol versi dan backup proyek tingkat pengantar dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (kontrol versi; backup proyek tingkat pengantar) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kontrol versi dan backup proyek tingkat pengantar bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kontrol versi dan backup proyek tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar diambil kasus yang memuat kontrol versi, lalu kontrol versi dan backup proyek tingkat pengantar dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kontrol versi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kontrol versi dan backup proyek tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kontrol versi dan backup proyek tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kontrol versi dan backup proyek tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, kontrol versi dan backup proyek tingkat pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang task dan prioritas". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang kontrol versi dan backup proyek tingkat pengantar dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Batas keabsahan uraian tentang task dan prioritas</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian task dan prioritas dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar task dan prioritas; Salah tafsir yang lazim mengenai task dan prioritas; Pertanyaan terbuka terkait task dan prioritas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang task dan prioritas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian task dan prioritas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian batas keabsahan uraian tentang task dan prioritas. Pada akhir subbab, pembaca sanggup membedakan task dari prioritas dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang task dan prioritas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian task dalam batas keabsahan uraian tentang task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: task dan prioritas dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — task; prioritas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang task dan prioritas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada task dan prioritas bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal task dan prioritas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang task dan prioritas diambil kasus yang memuat task, lalu task dan prioritas dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data task dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga task dan prioritas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang task dan prioritas. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, task dan prioritas meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang task dan prioritas. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang task dan prioritas dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian batas keabsahan uraian tentang task dan prioritas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai task — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang task dan prioritas</li>
    <li>Pokok hubungan dasar task pada subbab ini</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah task dan prioritas, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (task; prioritas) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang task dan prioritas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks task dan prioritas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada task dan prioritas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang task dan prioritas yang memuat task: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada task dan prioritas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada task diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada task dan prioritas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang task dan prioritas. Ruang subbab sebelumnya ("Pengertian task dan prioritas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian task dan prioritas dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada task dan prioritas ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian batas keabsahan uraian tentang task dan prioritas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai task — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai task dalam batas keabsahan uraian tentang task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: task dan prioritas dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — task; prioritas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang task dan prioritas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada task dan prioritas bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal task dan prioritas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang task dan prioritas diambil kasus yang memuat task, lalu task dan prioritas dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data task dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga task dan prioritas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang task dan prioritas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar task dan prioritas") dan subbab berikutnya ("Pertanyaan terbuka terkait task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar task dan prioritas" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang task dan prioritas dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada task dan prioritas, kekeliruan khas pembaca adalah tertukar antara task dan prioritas, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian batas keabsahan uraian tentang task dan prioritas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok task tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait task dalam batas keabsahan uraian tentang task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah task dan prioritas, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Istilah penyusunnya — task; prioritas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang task dan prioritas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks task dan prioritas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada task dan prioritas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang task dan prioritas yang memuat task: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada task dan prioritas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada task diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada task dan prioritas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang task dan prioritas. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai task dan prioritas") dan subbab berikutnya ("Sejarah singkat pemahaman tentang task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai task dan prioritas" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian batas keabsahan uraian tentang task dan prioritas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai task — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang task dalam batas keabsahan uraian tentang task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: task dan prioritas dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — task; prioritas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang task dan prioritas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada task dan prioritas bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal task dan prioritas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang task dan prioritas diambil kasus yang memuat task, lalu task dan prioritas dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data task dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga task dan prioritas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang task dan prioritas. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait task dan prioritas" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang task dan prioritas untuk dipakai pada bab berikutnya, "Bukti dan data mengenai task dan prioritas". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang task dan prioritas dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Bukti dan data mengenai task dan prioritas</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian task dan prioritas dan kedudukannya dalam bab ini; Penerapan task dan prioritas pada kasus nyata; Salah tafsir yang lazim mengenai task dan prioritas; Pertanyaan terbuka terkait task dan prioritas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai task dan prioritas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian task dan prioritas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian bukti dan data mengenai task dan prioritas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai task — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian task dalam bukti dan data mengenai task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti task dan prioritas sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — task; prioritas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai task dan prioritas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur task dan prioritas diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi task dan prioritas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus task dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada task dan prioritas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data task yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang task dan prioritas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai task dan prioritas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan task dan prioritas pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, task dan prioritas meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai task dan prioritas. Ke depan, hasilnya diteruskan ke "Penerapan task dan prioritas pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil task dan prioritas sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan task dan prioritas pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian bukti dan data mengenai task dan prioritas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok task tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan task dalam bukti dan data mengenai task dan prioritas</li>
    <li>Pokok prioritas pada kasus nyata pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: task dan prioritas dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — task; prioritas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai task dan prioritas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada task dan prioritas bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal task dan prioritas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai task dan prioritas diambil kasus yang memuat task, lalu task dan prioritas dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data task dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga task dan prioritas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai task dan prioritas. Ruang subbab sebelumnya ("Pengertian task dan prioritas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian task dan prioritas dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai task dan prioritas dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada task dan prioritas, kekeliruan khas pembaca adalah tertukar antara task dan prioritas, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian bukti dan data mengenai task dan prioritas. Pada akhir subbab, pembaca sanggup membedakan task dari prioritas dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai task dan prioritas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai task dalam bukti dan data mengenai task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah task dan prioritas, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — task; prioritas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai task dan prioritas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks task dan prioritas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada task dan prioritas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai task dan prioritas yang memuat task: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada task dan prioritas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada task diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada task dan prioritas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai task dan prioritas. Ruang subbab sebelumnya ("Penerapan task dan prioritas pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan task dan prioritas pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada task dan prioritas ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (HMI menampilkan proses dan alarm; historian menyimpan data historis); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian bukti dan data mengenai task dan prioritas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai task — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait task dalam bukti dan data mengenai task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: task dan prioritas dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (task; prioritas) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai task dan prioritas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada task dan prioritas bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal task dan prioritas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai task dan prioritas diambil kasus yang memuat task, lalu task dan prioritas dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data task dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga task dan prioritas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai task dan prioritas. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai task dan prioritas") dan subbab berikutnya ("Sejarah singkat pemahaman tentang task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai task dan prioritas" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai task dan prioritas dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian bukti dan data mengenai task dan prioritas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil task dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang task dalam bukti dan data mengenai task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah task dan prioritas, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (task; prioritas) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai task dan prioritas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks task dan prioritas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada task dan prioritas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai task dan prioritas yang memuat task: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada task dan prioritas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada task diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada task dan prioritas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai task dan prioritas. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait task dan prioritas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait task dan prioritas" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan task dan prioritas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan task dan prioritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan task dan prioritas secara tepat dalam rangkaian bukti dan data mengenai task dan prioritas. Pada akhir subbab, pembaca sanggup membedakan task dari prioritas dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai task dan prioritas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan task dalam bukti dan data mengenai task dan prioritas</li>
    <li>Pokok prioritas pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti task dan prioritas sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (task; prioritas) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai task dan prioritas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur task dan prioritas diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi task dan prioritas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus task dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada task dan prioritas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data task yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang task dan prioritas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai task dan prioritas. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang task dan prioritas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang task dan prioritas" sebagai bekal masuk; tanpa bekal itu, task dan prioritas kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai task dan prioritas untuk dipakai pada bab berikutnya, "Mekanisme di balik dokumentasi kode (komentar, cross-reference)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil task dan prioritas sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada task dan prioritas rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai task dan prioritas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Mekanisme di balik dokumentasi kode (komentar, cross-reference)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian dokumentasi kode (komentar, cross-reference) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference); Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference); Salah tafsir yang lazim mengenai dokumentasi kode (komentar, cross-reference). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik dokumentasi kode (komentar, cross-reference) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian dokumentasi kode (komentar, cross-reference) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian mekanisme di balik dokumentasi kode (komentar, cross-reference). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dokumentasi kode (komentar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian dokumentasi kode (komentar dalam mekanisme di balik dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dokumentasi kode (komentar, cross-reference), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Pembaca dikenalkan pada kosakata pokoknya — dokumentasi kode (komentar; cross-reference) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik dokumentasi kode (komentar, cross-reference), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dokumentasi kode (komentar, cross-reference).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik dokumentasi kode (komentar, cross-reference) yang memuat dokumentasi kode (komentar: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada dokumentasi kode (komentar, cross-reference) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dokumentasi kode (komentar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik dokumentasi kode (komentar, cross-reference). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dokumentasi kode (komentar, cross-reference) meletakkan bekal bagi seluruh rangkaian mekanisme di balik dokumentasi kode (komentar, cross-reference). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian mekanisme di balik dokumentasi kode (komentar, cross-reference). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dokumentasi kode (komentar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung dokumentasi kode (komentar pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dokumentasi kode (komentar, cross-reference) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (dokumentasi kode (komentar; cross-reference)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik dokumentasi kode (komentar, cross-reference) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dokumentasi kode (komentar, cross-reference) bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dokumentasi kode (komentar, cross-reference) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik dokumentasi kode (komentar, cross-reference) diambil kasus yang memuat dokumentasi kode (komentar, lalu dokumentasi kode (komentar, cross-reference) dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dokumentasi kode (komentar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dokumentasi kode (komentar, cross-reference) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik dokumentasi kode (komentar, cross-reference). Ruang subbab sebelumnya ("Pengertian dokumentasi kode (komentar, cross-reference) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian dokumentasi kode (komentar, cross-reference) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik dokumentasi kode (komentar, cross-reference) dengan pakem siklus scan PLC: baca input, eksekusi logika, tulis output; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian mekanisme di balik dokumentasi kode (komentar, cross-reference). Pada akhir subbab, pembaca sanggup membedakan dokumentasi kode (komentar dari cross-reference) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik dokumentasi kode (komentar, cross-reference).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok kegagalan model dokumentasi kode (komentar pada subbab ini</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dokumentasi kode (komentar, cross-reference) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (dokumentasi kode (komentar; cross-reference)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik dokumentasi kode (komentar, cross-reference) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dokumentasi kode (komentar, cross-reference) diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dokumentasi kode (komentar, cross-reference) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dokumentasi kode (komentar dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada dokumentasi kode (komentar, cross-reference), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dokumentasi kode (komentar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dokumentasi kode (komentar, cross-reference) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik dokumentasi kode (komentar, cross-reference) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dokumentasi kode (komentar, cross-reference) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian mekanisme di balik dokumentasi kode (komentar, cross-reference). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dokumentasi kode (komentar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai dokumentasi kode (komentar dalam mekanisme di balik dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dokumentasi kode (komentar, cross-reference), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (dokumentasi kode (komentar; cross-reference)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik dokumentasi kode (komentar, cross-reference) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dokumentasi kode (komentar, cross-reference).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik dokumentasi kode (komentar, cross-reference) yang memuat dokumentasi kode (komentar: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada dokumentasi kode (komentar, cross-reference) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dokumentasi kode (komentar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik dokumentasi kode (komentar, cross-reference) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)") dan subbab berikutnya ("Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada dokumentasi kode (komentar, cross-reference) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian mekanisme di balik dokumentasi kode (komentar, cross-reference). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dokumentasi kode (komentar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dokumentasi kode (komentar dalam mekanisme di balik dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dokumentasi kode (komentar, cross-reference) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — dokumentasi kode (komentar; cross-reference) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik dokumentasi kode (komentar, cross-reference), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dokumentasi kode (komentar, cross-reference) bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dokumentasi kode (komentar, cross-reference) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik dokumentasi kode (komentar, cross-reference) diambil kasus yang memuat dokumentasi kode (komentar, lalu dokumentasi kode (komentar, cross-reference) dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dokumentasi kode (komentar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dokumentasi kode (komentar, cross-reference) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik dokumentasi kode (komentar, cross-reference) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai dokumentasi kode (komentar, cross-reference)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik dokumentasi kode (komentar, cross-reference) dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian mekanisme di balik dokumentasi kode (komentar, cross-reference). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil dokumentasi kode (komentar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar dalam mekanisme di balik dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dokumentasi kode (komentar, cross-reference), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (dokumentasi kode (komentar; cross-reference)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik dokumentasi kode (komentar, cross-reference) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dokumentasi kode (komentar, cross-reference).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik dokumentasi kode (komentar, cross-reference) yang memuat dokumentasi kode (komentar: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada dokumentasi kode (komentar, cross-reference) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dokumentasi kode (komentar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dokumentasi kode (komentar, cross-reference), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik dokumentasi kode (komentar, cross-reference) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)") dan subbab berikutnya ("Sintesis sementara mengenai dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai dokumentasi kode (komentar, cross-reference)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai dokumentasi kode (komentar, cross-reference)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dokumentasi kode (komentar, cross-reference) secara tepat dalam rangkaian mekanisme di balik dokumentasi kode (komentar, cross-reference). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dokumentasi kode (komentar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai dokumentasi kode (komentar dalam mekanisme di balik dokumentasi kode (komentar, cross-reference)</li>
    <li>Pokok cross-reference) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dokumentasi kode (komentar, cross-reference) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — dokumentasi kode (komentar; cross-reference) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik dokumentasi kode (komentar, cross-reference), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dokumentasi kode (komentar, cross-reference) bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dokumentasi kode (komentar, cross-reference) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik dokumentasi kode (komentar, cross-reference) diambil kasus yang memuat dokumentasi kode (komentar, lalu dokumentasi kode (komentar, cross-reference) dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dokumentasi kode (komentar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dokumentasi kode (komentar, cross-reference) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik dokumentasi kode (komentar, cross-reference). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam dokumentasi kode (komentar, cross-reference)" sebagai bekal masuk; tanpa bekal itu, dokumentasi kode (komentar, cross-reference) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik dokumentasi kode (komentar, cross-reference) untuk dipakai pada bab berikutnya, "Studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik dokumentasi kode (komentar, cross-reference) dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian program organization unit (POU): program, function block (FB) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB); Batas keabsahan dan kegagalan model program organization unit (POU): program, function block (FB); Pertanyaan terbuka terkait program organization unit (POU): program, function block (FB). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian program organization unit (POU): program, function block (FB) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok program organization unit (POU): program tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian program organization unit (POU): program dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti program organization unit (POU): program, function block (FB) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — program organization unit (POU): program; function block (FB) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur program organization unit (POU): program, function block (FB) diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi program organization unit (POU): program, function block (FB) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus program organization unit (POU): program dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada program organization unit (POU): program, function block (FB), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data program organization unit (POU): program yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang program organization unit (POU): program, function block (FB) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, program organization unit (POU): program, function block (FB) meletakkan bekal bagi seluruh rangkaian studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil program organization unit (POU): program, function block (FB) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan program organization unit (POU): program dari function block (FB) dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung program organization unit (POU): program pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti program organization unit (POU): program, function block (FB) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (program organization unit (POU): program; function block (FB)) diurai lebih dulu, sebab kekeliruan pada studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur program organization unit (POU): program, function block (FB) diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi program organization unit (POU): program, function block (FB) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus program organization unit (POU): program dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada program organization unit (POU): program, function block (FB), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data program organization unit (POU): program yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang program organization unit (POU): program, function block (FB) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian program organization unit (POU): program, function block (FB) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian program organization unit (POU): program, function block (FB) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil program organization unit (POU): program, function block (FB) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok program organization unit (POU): program tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata</li>
    <li>Pokok kegagalan model program organization unit (POU): program pada subbab ini</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah program organization unit (POU): program, function block (FB), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — program organization unit (POU): program; function block (FB) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks program organization unit (POU): program, function block (FB).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada program organization unit (POU): program, function block (FB), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata yang memuat program organization unit (POU): program: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada program organization unit (POU): program, function block (FB) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program organization unit (POU): program diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada program organization unit (POU): program, function block (FB), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)") dan subbab berikutnya ("Pertanyaan terbuka terkait program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai program organization unit (POU): program — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait program organization unit (POU): program dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: program organization unit (POU): program, function block (FB) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — program organization unit (POU): program; function block (FB) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada program organization unit (POU): program, function block (FB) bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal program organization unit (POU): program, function block (FB) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata diambil kasus yang memuat program organization unit (POU): program, lalu program organization unit (POU): program, function block (FB) dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program organization unit (POU): program dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga program organization unit (POU): program, function block (FB) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model program organization unit (POU): program, function block (FB)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil program organization unit (POU): program dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang program organization unit (POU): program dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah program organization unit (POU): program, function block (FB), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — program organization unit (POU): program; function block (FB) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks program organization unit (POU): program, function block (FB).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada program organization unit (POU): program, function block (FB), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata yang memuat program organization unit (POU): program: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada program organization unit (POU): program, function block (FB) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program organization unit (POU): program diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada program organization unit (POU): program, function block (FB), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait program organization unit (POU): program, function block (FB)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok program organization unit (POU): program tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan program organization unit (POU): program dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah program organization unit (POU): program, function block (FB), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — program organization unit (POU): program; function block (FB) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks program organization unit (POU): program, function block (FB).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada program organization unit (POU): program, function block (FB), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata yang memuat program organization unit (POU): program: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada program organization unit (POU): program, function block (FB) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program organization unit (POU): program diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada program organization unit (POU): program, function block (FB), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)") dan subbab berikutnya ("Sintesis sementara mengenai program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai program organization unit (POU): program, function block (FB)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada program organization unit (POU): program, function block (FB) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (HMI menampilkan proses dan alarm; historian menyimpan data historis); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai program organization unit (POU): program, function block (FB)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan program organization unit (POU): program, function block (FB) secara tepat dalam rangkaian studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan program organization unit (POU): program dari function block (FB) dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai program organization unit (POU): program dalam studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata</li>
    <li>Pokok function block (FB) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah program organization unit (POU): program, function block (FB), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (program organization unit (POU): program; function block (FB)) diurai lebih dulu, sebab kekeliruan pada studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks program organization unit (POU): program, function block (FB).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada program organization unit (POU): program, function block (FB), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata yang memuat program organization unit (POU): program: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada program organization unit (POU): program, function block (FB) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program organization unit (POU): program diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada program organization unit (POU): program, function block (FB), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan program organization unit (POU): program, function block (FB)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan program organization unit (POU): program, function block (FB)" sebagai bekal masuk; tanpa bekal itu, program organization unit (POU): program, function block (FB) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: program organization unit (POU): program, function block (FB) pada sistem nyata untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "POU dan Function Block: Organisasi Program PLC yang Modular" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular. Ruang subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok PLC, SCADA, dan Otomasi Pabrik. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: POU dan Function Block: Organisasi Program PLC yang Modular dengan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
