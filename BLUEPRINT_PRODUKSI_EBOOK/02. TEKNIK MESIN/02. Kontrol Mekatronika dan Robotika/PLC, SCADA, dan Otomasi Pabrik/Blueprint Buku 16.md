<h1>Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat lunak PLC; lima bahasa: ladder diagram (LD), function block diagram (FBD), structured text (ST), sequential function chart (SFC), instruction list (IL — usang sejak edisi 3, disebut untuk migrasi); kekuatan dan kelemahan tiap bahasa; organisasi program (POU) ringkas — detail organisasi milik Buku 18 (Kontrol Mekatronika dan Robotika); standar tugas (task) dan model eksekusi; portabilitas antar-vendor. TIDAK membahas instruksi detail per bahasa (milik Buku 15 dan 17 (Kontrol Mekatronika dan Robotika)), tidak membahas standar komunikasi (milik Buku 20 (Kontrol Mekatronika dan Robotika)), dan tidak membahas pemilihan vendor PLC detail (di luar cakupan seri ini)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL untuk dipakai pada bab berikutnya, "Keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian kekuatan dan kelemahan tiap bahasa dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa; Salah tafsir yang lazim mengenai kekuatan dan kelemahan tiap bahasa; Pertanyaan terbuka terkait kekuatan dan kelemahan tiap bahasa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kekuatan dan kelemahan tiap bahasa dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kekuatan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kekuatan dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kekuatan dan kelemahan tiap bahasa, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — kekuatan; kelemahan tiap bahasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kekuatan dan kelemahan tiap bahasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini yang memuat kekuatan: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada kekuatan dan kelemahan tiap bahasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kekuatan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kekuatan dan kelemahan tiap bahasa meletakkan bekal bagi seluruh rangkaian keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan kekuatan dari kelemahan tiap bahasa dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model kekuatan pada subbab ini</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kekuatan dan kelemahan tiap bahasa sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — kekuatan; kelemahan tiap bahasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kekuatan dan kelemahan tiap bahasa diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kekuatan dan kelemahan tiap bahasa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kekuatan dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada kekuatan dan kelemahan tiap bahasa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kekuatan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kekuatan dan kelemahan tiap bahasa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian kekuatan dan kelemahan tiap bahasa dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kekuatan dan kelemahan tiap bahasa dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kekuatan dan kelemahan tiap bahasa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan kekuatan dari kelemahan tiap bahasa dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kekuatan dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kekuatan dan kelemahan tiap bahasa, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — kekuatan; kelemahan tiap bahasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kekuatan dan kelemahan tiap bahasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini yang memuat kekuatan: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada kekuatan dan kelemahan tiap bahasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kekuatan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa") dan subbab berikutnya ("Pertanyaan terbuka terkait kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kekuatan dan kelemahan tiap bahasa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan kekuatan dari kelemahan tiap bahasa dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kekuatan dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kekuatan dan kelemahan tiap bahasa sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — kekuatan; kelemahan tiap bahasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kekuatan dan kelemahan tiap bahasa diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kekuatan dan kelemahan tiap bahasa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kekuatan dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada kekuatan dan kelemahan tiap bahasa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kekuatan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kekuatan dan kelemahan tiap bahasa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kekuatan dan kelemahan tiap bahasa") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kekuatan dan kelemahan tiap bahasa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan kekuatan dari kelemahan tiap bahasa dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kekuatan dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kekuatan dan kelemahan tiap bahasa dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — kekuatan; kelemahan tiap bahasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kekuatan dan kelemahan tiap bahasa bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kekuatan dan kelemahan tiap bahasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini diambil kasus yang memuat kekuatan, lalu kekuatan dan kelemahan tiap bahasa dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kekuatan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kekuatan dan kelemahan tiap bahasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kekuatan dan kelemahan tiap bahasa") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kekuatan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kekuatan dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kekuatan dan kelemahan tiap bahasa, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (kekuatan; kelemahan tiap bahasa) diurai lebih dulu, sebab kekeliruan pada keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kekuatan dan kelemahan tiap bahasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini yang memuat kekuatan: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada kekuatan dan kelemahan tiap bahasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kekuatan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa") dan subbab berikutnya ("Sintesis sementara mengenai kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan kekuatan dari kelemahan tiap bahasa dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kekuatan dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kekuatan dan kelemahan tiap bahasa dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (kekuatan; kelemahan tiap bahasa) diurai lebih dulu, sebab kekeliruan pada keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kekuatan dan kelemahan tiap bahasa bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kekuatan dan kelemahan tiap bahasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini diambil kasus yang memuat kekuatan, lalu kekuatan dan kelemahan tiap bahasa dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kekuatan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kekuatan dan kelemahan tiap bahasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan kekuatan dan kelemahan tiap bahasa dengan bahasan lain di buku ini dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian kekuatan dan kelemahan tiap bahasa dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar kekuatan dan kelemahan tiap bahasa; Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata; Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kekuatan dan kelemahan tiap bahasa dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kekuatan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kekuatan dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kekuatan dan kelemahan tiap bahasa sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — kekuatan; kelemahan tiap bahasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kekuatan dan kelemahan tiap bahasa diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kekuatan dan kelemahan tiap bahasa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kekuatan dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada kekuatan dan kelemahan tiap bahasa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kekuatan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kekuatan dan kelemahan tiap bahasa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kekuatan dan kelemahan tiap bahasa meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kekuatan dan kelemahan tiap bahasa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kekuatan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok hubungan dasar kekuatan pada subbab ini</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kekuatan dan kelemahan tiap bahasa, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — kekuatan; kelemahan tiap bahasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kekuatan dan kelemahan tiap bahasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa yang memuat kekuatan: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada kekuatan dan kelemahan tiap bahasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kekuatan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Pengertian kekuatan dan kelemahan tiap bahasa dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kekuatan dan kelemahan tiap bahasa dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kekuatan dan kelemahan tiap bahasa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Pada akhir subbab, pembaca sanggup membedakan kekuatan dari kelemahan tiap bahasa dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kekuatan dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kekuatan dan kelemahan tiap bahasa dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — kekuatan; kelemahan tiap bahasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kekuatan dan kelemahan tiap bahasa bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kekuatan dan kelemahan tiap bahasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa diambil kasus yang memuat kekuatan, lalu kekuatan dan kelemahan tiap bahasa dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kekuatan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kekuatan dan kelemahan tiap bahasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kekuatan dan kelemahan tiap bahasa") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kekuatan dan kelemahan tiap bahasa, kekeliruan khas pembaca adalah tertukar antara kekuatan dan kelemahan tiap bahasa, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Pada akhir subbab, pembaca sanggup membedakan kekuatan dari kelemahan tiap bahasa dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kegagalan model kekuatan pada subbab ini</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kekuatan dan kelemahan tiap bahasa sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — kekuatan; kelemahan tiap bahasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kekuatan dan kelemahan tiap bahasa diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kekuatan dan kelemahan tiap bahasa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kekuatan dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada kekuatan dan kelemahan tiap bahasa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kekuatan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kekuatan dan kelemahan tiap bahasa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kekuatan dan kelemahan tiap bahasa sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Pada akhir subbab, pembaca sanggup membedakan kekuatan dari kelemahan tiap bahasa dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kekuatan dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kekuatan dan kelemahan tiap bahasa, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — kekuatan; kelemahan tiap bahasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kekuatan dan kelemahan tiap bahasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa yang memuat kekuatan: diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada kekuatan dan kelemahan tiap bahasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kekuatan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kekuatan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kekuatan dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kekuatan dan kelemahan tiap bahasa dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — kekuatan; kelemahan tiap bahasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kekuatan dan kelemahan tiap bahasa bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kekuatan dan kelemahan tiap bahasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa diambil kasus yang memuat kekuatan, lalu kekuatan dan kelemahan tiap bahasa dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kekuatan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kekuatan dan kelemahan tiap bahasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa") dan subbab berikutnya ("Sintesis sementara mengenai kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Pada akhir subbab, pembaca sanggup membedakan kekuatan dari kelemahan tiap bahasa dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kekuatan dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kekuatan dan kelemahan tiap bahasa, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — kekuatan; kelemahan tiap bahasa — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kekuatan dan kelemahan tiap bahasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa yang memuat kekuatan: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada kekuatan dan kelemahan tiap bahasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kekuatan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang kekuatan dan kelemahan tiap bahasa untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD)". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian lima bahasa: ladder diagram (LD), function block diagram (FBD) dan kedudukannya dalam bab ini; Mekanisme lima bahasa: ladder diagram (LD), function block diagram (FBD) langkah demi langkah; Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD); Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian lima bahasa: ladder diagram (LD), function block diagram (FBD) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lima bahasa: ladder diagram (LD) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian lima bahasa: ladder diagram (LD) dalam besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok function block diagram (FBD) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lima bahasa: ladder diagram (LD), function block diagram (FBD), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — lima bahasa: ladder diagram (LD); function block diagram (FBD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lima bahasa: ladder diagram (LD), function block diagram (FBD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lima bahasa: ladder diagram (LD), function block diagram (FBD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD) yang memuat lima bahasa: ladder diagram (LD): diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada lima bahasa: ladder diagram (LD), function block diagram (FBD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lima bahasa: ladder diagram (LD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lima bahasa: ladder diagram (LD), function block diagram (FBD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab berikutnya ("Mekanisme lima bahasa: ladder diagram (LD), function block diagram (FBD) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, lima bahasa: ladder diagram (LD), function block diagram (FBD) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Ke depan, hasilnya diteruskan ke "Mekanisme lima bahasa: ladder diagram (LD), function block diagram (FBD) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme lima bahasa: ladder diagram (LD), function block diagram (FBD) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lima bahasa: ladder diagram (LD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme lima bahasa: ladder diagram (LD) dalam besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok function block diagram (FBD) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — lima bahasa: ladder diagram (LD); function block diagram (FBD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lima bahasa: ladder diagram (LD), function block diagram (FBD) diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lima bahasa: ladder diagram (LD), function block diagram (FBD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lima bahasa: ladder diagram (LD) dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada lima bahasa: ladder diagram (LD), function block diagram (FBD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lima bahasa: ladder diagram (LD) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lima bahasa: ladder diagram (LD), function block diagram (FBD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab sebelumnya ("Pengertian lima bahasa: ladder diagram (LD), function block diagram (FBD) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian lima bahasa: ladder diagram (LD), function block diagram (FBD) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada lima bahasa: ladder diagram (LD), function block diagram (FBD) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lima bahasa: ladder diagram (LD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung lima bahasa: ladder diagram (LD) pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lima bahasa: ladder diagram (LD), function block diagram (FBD) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (lima bahasa: ladder diagram (LD); function block diagram (FBD)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lima bahasa: ladder diagram (LD), function block diagram (FBD) bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lima bahasa: ladder diagram (LD), function block diagram (FBD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD) diambil kasus yang memuat lima bahasa: ladder diagram (LD), lalu lima bahasa: ladder diagram (LD), function block diagram (FBD) dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lima bahasa: ladder diagram (LD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lima bahasa: ladder diagram (LD), function block diagram (FBD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab sebelumnya ("Mekanisme lima bahasa: ladder diagram (LD), function block diagram (FBD) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme lima bahasa: ladder diagram (LD), function block diagram (FBD) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD) dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lima bahasa: ladder diagram (LD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok kegagalan model lima bahasa: ladder diagram (LD) pada subbab ini</li>
    <li>Pokok function block diagram (FBD) pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — lima bahasa: ladder diagram (LD); function block diagram (FBD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lima bahasa: ladder diagram (LD), function block diagram (FBD) diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lima bahasa: ladder diagram (LD), function block diagram (FBD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lima bahasa: ladder diagram (LD) dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada lima bahasa: ladder diagram (LD), function block diagram (FBD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lima bahasa: ladder diagram (LD) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lima bahasa: ladder diagram (LD), function block diagram (FBD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang lima bahasa: ladder diagram (LD), function block diagram (FBD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang lima bahasa: ladder diagram (LD), function block diagram (FBD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil lima bahasa: ladder diagram (LD) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang lima bahasa: ladder diagram (LD) dalam besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok function block diagram (FBD) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lima bahasa: ladder diagram (LD), function block diagram (FBD), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — lima bahasa: ladder diagram (LD); function block diagram (FBD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lima bahasa: ladder diagram (LD), function block diagram (FBD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lima bahasa: ladder diagram (LD), function block diagram (FBD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD) yang memuat lima bahasa: ladder diagram (LD): diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada lima bahasa: ladder diagram (LD), function block diagram (FBD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lima bahasa: ladder diagram (LD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lima bahasa: ladder diagram (LD), function block diagram (FBD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada lima bahasa: ladder diagram (LD), function block diagram (FBD) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan portabilitas antar-vendor". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Contoh penerapan gagasan portabilitas antar-vendor</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian portabilitas antar-vendor dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar portabilitas antar-vendor; Penerapan portabilitas antar-vendor pada kasus nyata; Batas keabsahan dan kegagalan model portabilitas antar-vendor. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan portabilitas antar-vendor sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian portabilitas antar-vendor dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian contoh penerapan gagasan portabilitas antar-vendor. Pada akhir subbab, pembaca sanggup membedakan portabilitas antar-vendor dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan portabilitas antar-vendor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian portabilitas antar-vendor dalam contoh penerapan gagasan portabilitas antar-vendor</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah portabilitas antar-vendor, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — portabilitas antar-vendor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan portabilitas antar-vendor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks portabilitas antar-vendor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada portabilitas antar-vendor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan portabilitas antar-vendor yang memuat portabilitas antar-vendor: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada portabilitas antar-vendor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada portabilitas antar-vendor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada portabilitas antar-vendor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan portabilitas antar-vendor. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, portabilitas antar-vendor meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan portabilitas antar-vendor. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian contoh penerapan gagasan portabilitas antar-vendor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai portabilitas antar-vendor — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan portabilitas antar-vendor</li>
    <li>Pokok hubungan dasar portabilitas antar-vendor pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah portabilitas antar-vendor, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Unsur istilah yang menyusunnya (portabilitas antar-vendor) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan portabilitas antar-vendor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks portabilitas antar-vendor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada portabilitas antar-vendor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan portabilitas antar-vendor yang memuat portabilitas antar-vendor: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada portabilitas antar-vendor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada portabilitas antar-vendor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada portabilitas antar-vendor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan portabilitas antar-vendor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian portabilitas antar-vendor dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan portabilitas antar-vendor pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian portabilitas antar-vendor dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan portabilitas antar-vendor pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada portabilitas antar-vendor ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan portabilitas antar-vendor pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian contoh penerapan gagasan portabilitas antar-vendor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai portabilitas antar-vendor — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan portabilitas antar-vendor pada kasus nyata dalam contoh penerapan gagasan portabilitas antar-vendor</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: portabilitas antar-vendor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (portabilitas antar-vendor) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan portabilitas antar-vendor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada portabilitas antar-vendor bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal portabilitas antar-vendor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan portabilitas antar-vendor diambil kasus yang memuat portabilitas antar-vendor, lalu portabilitas antar-vendor dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data portabilitas antar-vendor dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga portabilitas antar-vendor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan portabilitas antar-vendor. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar portabilitas antar-vendor") dan subbab berikutnya ("Batas keabsahan dan kegagalan model portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar portabilitas antar-vendor" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan portabilitas antar-vendor dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada portabilitas antar-vendor, kekeliruan khas pembaca adalah tertukar antara portabilitas antar-vendor dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian contoh penerapan gagasan portabilitas antar-vendor. Pada akhir subbab, pembaca sanggup membedakan portabilitas antar-vendor dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan portabilitas antar-vendor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan portabilitas antar-vendor</li>
    <li>Pokok kegagalan model portabilitas antar-vendor pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah portabilitas antar-vendor, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — portabilitas antar-vendor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan portabilitas antar-vendor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks portabilitas antar-vendor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada portabilitas antar-vendor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan portabilitas antar-vendor yang memuat portabilitas antar-vendor: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada portabilitas antar-vendor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada portabilitas antar-vendor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada portabilitas antar-vendor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan portabilitas antar-vendor. Ruang subbab sebelumnya ("Penerapan portabilitas antar-vendor pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan portabilitas antar-vendor pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian contoh penerapan gagasan portabilitas antar-vendor. Pada akhir subbab, pembaca sanggup membedakan portabilitas antar-vendor dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan portabilitas antar-vendor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam portabilitas antar-vendor dalam contoh penerapan gagasan portabilitas antar-vendor</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti portabilitas antar-vendor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — portabilitas antar-vendor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan portabilitas antar-vendor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur portabilitas antar-vendor diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi portabilitas antar-vendor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus portabilitas antar-vendor dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada portabilitas antar-vendor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data portabilitas antar-vendor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang portabilitas antar-vendor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan portabilitas antar-vendor. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model portabilitas antar-vendor" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan portabilitas antar-vendor untuk dipakai pada bab berikutnya, "Bukti dan data mengenai standar tugas (task) dan model eksekusi". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil portabilitas antar-vendor sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Bukti dan data mengenai standar tugas (task) dan model eksekusi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini; Mekanisme standar tugas (task) dan model eksekusi langkah demi langkah; Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi; Batas keabsahan dan kegagalan model standar tugas (task) dan model eksekusi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai standar tugas (task) dan model eksekusi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian bukti dan data mengenai standar tugas (task) dan model eksekusi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok standar tugas (task) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian standar tugas (task) dalam bukti dan data mengenai standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar tugas (task) dan model eksekusi sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai standar tugas (task) dan model eksekusi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar tugas (task) dan model eksekusi diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar tugas (task) dan model eksekusi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar tugas (task) dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada standar tugas (task) dan model eksekusi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar tugas (task) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar tugas (task) dan model eksekusi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai standar tugas (task) dan model eksekusi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme standar tugas (task) dan model eksekusi langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, standar tugas (task) dan model eksekusi meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai standar tugas (task) dan model eksekusi. Ke depan, hasilnya diteruskan ke "Mekanisme standar tugas (task) dan model eksekusi langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar tugas (task) dan model eksekusi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme standar tugas (task) dan model eksekusi langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian bukti dan data mengenai standar tugas (task) dan model eksekusi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil standar tugas (task) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme standar tugas (task) dalam bukti dan data mengenai standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi langkah demi langkah pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar tugas (task) dan model eksekusi sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — standar tugas (task); model eksekusi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai standar tugas (task) dan model eksekusi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar tugas (task) dan model eksekusi diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar tugas (task) dan model eksekusi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar tugas (task) dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada standar tugas (task) dan model eksekusi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar tugas (task) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar tugas (task) dan model eksekusi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai standar tugas (task) dan model eksekusi. Ruang subbab sebelumnya ("Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar tugas (task) dan model eksekusi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada standar tugas (task) dan model eksekusi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai standar tugas (task) dan model eksekusi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian bukti dan data mengenai standar tugas (task) dan model eksekusi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai standar tugas (task) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai standar tugas (task) dan model eksekusi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung standar tugas (task) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: standar tugas (task) dan model eksekusi dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai standar tugas (task) dan model eksekusi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada standar tugas (task) dan model eksekusi bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal standar tugas (task) dan model eksekusi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai standar tugas (task) dan model eksekusi diambil kasus yang memuat standar tugas (task), lalu standar tugas (task) dan model eksekusi dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data standar tugas (task) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga standar tugas (task) dan model eksekusi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai standar tugas (task) dan model eksekusi. Ruang subbab sebelumnya ("Mekanisme standar tugas (task) dan model eksekusi langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme standar tugas (task) dan model eksekusi langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai standar tugas (task) dan model eksekusi dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian bukti dan data mengenai standar tugas (task) dan model eksekusi. Pada akhir subbab, pembaca sanggup membedakan standar tugas (task) dari model eksekusi dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai standar tugas (task) dan model eksekusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai standar tugas (task) dan model eksekusi</li>
    <li>Pokok kegagalan model standar tugas (task) pada subbab ini</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar tugas (task) dan model eksekusi sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai standar tugas (task) dan model eksekusi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar tugas (task) dan model eksekusi diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar tugas (task) dan model eksekusi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar tugas (task) dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada standar tugas (task) dan model eksekusi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar tugas (task) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar tugas (task) dan model eksekusi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai standar tugas (task) dan model eksekusi. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar tugas (task) dan model eksekusi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian bukti dan data mengenai standar tugas (task) dan model eksekusi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok standar tugas (task) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait standar tugas (task) dalam bukti dan data mengenai standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah standar tugas (task) dan model eksekusi, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Unsur istilah yang menyusunnya (standar tugas (task); model eksekusi) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai standar tugas (task) dan model eksekusi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks standar tugas (task) dan model eksekusi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada standar tugas (task) dan model eksekusi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai standar tugas (task) dan model eksekusi yang memuat standar tugas (task): diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada standar tugas (task) dan model eksekusi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada standar tugas (task) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada standar tugas (task) dan model eksekusi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai standar tugas (task) dan model eksekusi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian bukti dan data mengenai standar tugas (task) dan model eksekusi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok standar tugas (task) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang standar tugas (task) dalam bukti dan data mengenai standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar tugas (task) dan model eksekusi sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Istilah penyusunnya — standar tugas (task); model eksekusi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai standar tugas (task) dan model eksekusi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar tugas (task) dan model eksekusi diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar tugas (task) dan model eksekusi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar tugas (task) dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada standar tugas (task) dan model eksekusi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar tugas (task) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar tugas (task) dan model eksekusi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai standar tugas (task) dan model eksekusi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar tugas (task) dan model eksekusi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian bukti dan data mengenai standar tugas (task) dan model eksekusi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai standar tugas (task) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam standar tugas (task) dalam bukti dan data mengenai standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar tugas (task) dan model eksekusi sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (standar tugas (task); model eksekusi) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai standar tugas (task) dan model eksekusi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar tugas (task) dan model eksekusi diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar tugas (task) dan model eksekusi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar tugas (task) dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada standar tugas (task) dan model eksekusi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar tugas (task) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar tugas (task) dan model eksekusi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai standar tugas (task) dan model eksekusi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai standar tugas (task) dan model eksekusi untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar tugas (task) dan model eksekusi sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi; Penerapan standar tugas (task) dan model eksekusi pada kasus nyata; Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Pada akhir subbab, pembaca sanggup membedakan standar tugas (task) dari model eksekusi dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian standar tugas (task) dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: standar tugas (task) dan model eksekusi dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — standar tugas (task); model eksekusi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada standar tugas (task) dan model eksekusi bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal standar tugas (task) dan model eksekusi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi diambil kasus yang memuat standar tugas (task), lalu standar tugas (task) dan model eksekusi dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data standar tugas (task) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga standar tugas (task) dan model eksekusi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, standar tugas (task) dan model eksekusi meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Pada akhir subbab, pembaca sanggup membedakan standar tugas (task) dari model eksekusi dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung standar tugas (task) pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: standar tugas (task) dan model eksekusi dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada standar tugas (task) dan model eksekusi bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal standar tugas (task) dan model eksekusi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi diambil kasus yang memuat standar tugas (task), lalu standar tugas (task) dan model eksekusi dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data standar tugas (task) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga standar tugas (task) dan model eksekusi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan standar tugas (task) dan model eksekusi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan standar tugas (task) dan model eksekusi pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan standar tugas (task) dan model eksekusi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Pada akhir subbab, pembaca sanggup membedakan standar tugas (task) dari model eksekusi dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan standar tugas (task) dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah standar tugas (task) dan model eksekusi, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks standar tugas (task) dan model eksekusi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada standar tugas (task) dan model eksekusi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi yang memuat standar tugas (task): diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada standar tugas (task) dan model eksekusi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada standar tugas (task) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada standar tugas (task) dan model eksekusi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada standar tugas (task) dan model eksekusi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil standar tugas (task) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai standar tugas (task) dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: standar tugas (task) dan model eksekusi dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — standar tugas (task); model eksekusi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada standar tugas (task) dan model eksekusi bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal standar tugas (task) dan model eksekusi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi diambil kasus yang memuat standar tugas (task), lalu standar tugas (task) dan model eksekusi dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data standar tugas (task) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga standar tugas (task) dan model eksekusi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Ruang subbab sebelumnya ("Penerapan standar tugas (task) dan model eksekusi pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan standar tugas (task) dan model eksekusi pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada standar tugas (task) dan model eksekusi, kekeliruan khas pembaca adalah tertukar antara standar tugas (task) dan model eksekusi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Pada akhir subbab, pembaca sanggup membedakan standar tugas (task) dari model eksekusi dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait standar tugas (task) dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar tugas (task) dan model eksekusi sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar tugas (task) dan model eksekusi diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar tugas (task) dan model eksekusi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar tugas (task) dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada standar tugas (task) dan model eksekusi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar tugas (task) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar tugas (task) dan model eksekusi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar tugas (task) dan model eksekusi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai standar tugas (task) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang standar tugas (task) dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah standar tugas (task) dan model eksekusi, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks standar tugas (task) dan model eksekusi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada standar tugas (task) dan model eksekusi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi yang memuat standar tugas (task): diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada standar tugas (task) dan model eksekusi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada standar tugas (task) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada standar tugas (task) dan model eksekusi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil standar tugas (task) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam standar tugas (task) dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: standar tugas (task) dan model eksekusi dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada standar tugas (task) dan model eksekusi bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal standar tugas (task) dan model eksekusi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi diambil kasus yang memuat standar tugas (task), lalu standar tugas (task) dan model eksekusi dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data standar tugas (task) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga standar tugas (task) dan model eksekusi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami standar tugas (task) dan model eksekusi dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui besaran penentu dan hubungan dasar kekuatan dan kelemahan tiap bahasa; Mekanisme kekuatan dan kelemahan tiap bahasa langkah demi langkah; Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata; Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kekuatan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok hubungan dasar kekuatan pada subbab ini</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kekuatan dan kelemahan tiap bahasa sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — kekuatan; kelemahan tiap bahasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kekuatan dan kelemahan tiap bahasa diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kekuatan dan kelemahan tiap bahasa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kekuatan dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada kekuatan dan kelemahan tiap bahasa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kekuatan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kekuatan dan kelemahan tiap bahasa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Ruang subbab berikutnya ("Mekanisme kekuatan dan kelemahan tiap bahasa langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kekuatan dan kelemahan tiap bahasa meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Ke depan, hasilnya diteruskan ke "Mekanisme kekuatan dan kelemahan tiap bahasa langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kekuatan dan kelemahan tiap bahasa sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kekuatan dan kelemahan tiap bahasa rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem interlock dan relai keselamatan terpisah dari logika proses biasa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme kekuatan dan kelemahan tiap bahasa langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kekuatan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kekuatan dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa langkah demi langkah pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kekuatan dan kelemahan tiap bahasa dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — kekuatan; kelemahan tiap bahasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kekuatan dan kelemahan tiap bahasa bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kekuatan dan kelemahan tiap bahasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa diambil kasus yang memuat kekuatan, lalu kekuatan dan kelemahan tiap bahasa dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kekuatan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kekuatan dan kelemahan tiap bahasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kekuatan dan kelemahan tiap bahasa") dan subbab berikutnya ("Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kekuatan dan kelemahan tiap bahasa, kekeliruan khas pembaca adalah tertukar antara kekuatan dan kelemahan tiap bahasa, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kekuatan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kekuatan dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa pada kasus nyata pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kekuatan dan kelemahan tiap bahasa dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — kekuatan; kelemahan tiap bahasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kekuatan dan kelemahan tiap bahasa bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kekuatan dan kelemahan tiap bahasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa diambil kasus yang memuat kekuatan, lalu kekuatan dan kelemahan tiap bahasa dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kekuatan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kekuatan dan kelemahan tiap bahasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme kekuatan dan kelemahan tiap bahasa langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kekuatan dan kelemahan tiap bahasa langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kekuatan dan kelemahan tiap bahasa, kekeliruan khas pembaca adalah tertukar antara kekuatan dan kelemahan tiap bahasa, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kekuatan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kegagalan model kekuatan pada subbab ini</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kekuatan dan kelemahan tiap bahasa, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — kekuatan; kelemahan tiap bahasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kekuatan dan kelemahan tiap bahasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa yang memuat kekuatan: diketahui dan ditanyakan ditulis lebih dulu, pakem siklus scan PLC: baca input, eksekusi logika, tulis output diterapkan pada kekuatan dan kelemahan tiap bahasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kekuatan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kekuatan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kekuatan dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kekuatan dan kelemahan tiap bahasa, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (kekuatan; kelemahan tiap bahasa) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kekuatan dan kelemahan tiap bahasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa yang memuat kekuatan: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada kekuatan dan kelemahan tiap bahasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kekuatan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa") dan subbab berikutnya ("Sintesis sementara mengenai kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Pada akhir subbab, pembaca sanggup membedakan kekuatan dari kelemahan tiap bahasa dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kekuatan dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kekuatan dan kelemahan tiap bahasa, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (kekuatan; kelemahan tiap bahasa) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kekuatan dan kelemahan tiap bahasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa yang memuat kekuatan: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada kekuatan dan kelemahan tiap bahasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kekuatan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami kekuatan dan kelemahan tiap bahasa untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang portabilitas antar-vendor". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Salah tafsir yang lazim tentang portabilitas antar-vendor</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui mekanisme portabilitas antar-vendor langkah demi langkah; Penerapan portabilitas antar-vendor pada kasus nyata; Pertanyaan terbuka terkait portabilitas antar-vendor; Sejarah singkat pemahaman tentang portabilitas antar-vendor. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang portabilitas antar-vendor sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme portabilitas antar-vendor langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian salah tafsir yang lazim tentang portabilitas antar-vendor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok portabilitas antar-vendor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme portabilitas antar-vendor langkah demi langkah dalam salah tafsir yang lazim tentang portabilitas antar-vendor</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti portabilitas antar-vendor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Unsur istilah yang menyusunnya (portabilitas antar-vendor) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang portabilitas antar-vendor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur portabilitas antar-vendor diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi portabilitas antar-vendor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus portabilitas antar-vendor dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada portabilitas antar-vendor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data portabilitas antar-vendor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang portabilitas antar-vendor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang portabilitas antar-vendor. Ruang subbab berikutnya ("Penerapan portabilitas antar-vendor pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, portabilitas antar-vendor meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang portabilitas antar-vendor. Ke depan, hasilnya diteruskan ke "Penerapan portabilitas antar-vendor pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil portabilitas antar-vendor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada portabilitas antar-vendor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang portabilitas antar-vendor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan portabilitas antar-vendor pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian salah tafsir yang lazim tentang portabilitas antar-vendor. Pada akhir subbab, pembaca sanggup membedakan portabilitas antar-vendor dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang portabilitas antar-vendor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan portabilitas antar-vendor pada kasus nyata dalam salah tafsir yang lazim tentang portabilitas antar-vendor</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah portabilitas antar-vendor, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (portabilitas antar-vendor) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang portabilitas antar-vendor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks portabilitas antar-vendor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada portabilitas antar-vendor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang portabilitas antar-vendor yang memuat portabilitas antar-vendor: diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada portabilitas antar-vendor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada portabilitas antar-vendor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada portabilitas antar-vendor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang portabilitas antar-vendor. Ruang subbab sebelumnya ("Mekanisme portabilitas antar-vendor langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme portabilitas antar-vendor langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada portabilitas antar-vendor ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian salah tafsir yang lazim tentang portabilitas antar-vendor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai portabilitas antar-vendor — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait portabilitas antar-vendor dalam salah tafsir yang lazim tentang portabilitas antar-vendor</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti portabilitas antar-vendor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — portabilitas antar-vendor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang portabilitas antar-vendor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur portabilitas antar-vendor diringkas oleh pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi portabilitas antar-vendor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus portabilitas antar-vendor dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada portabilitas antar-vendor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data portabilitas antar-vendor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang portabilitas antar-vendor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang portabilitas antar-vendor. Ruang subbab sebelumnya ("Penerapan portabilitas antar-vendor pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan portabilitas antar-vendor pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil portabilitas antar-vendor sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian salah tafsir yang lazim tentang portabilitas antar-vendor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai portabilitas antar-vendor — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang portabilitas antar-vendor dalam salah tafsir yang lazim tentang portabilitas antar-vendor</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti portabilitas antar-vendor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — portabilitas antar-vendor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang portabilitas antar-vendor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur portabilitas antar-vendor diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi portabilitas antar-vendor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus portabilitas antar-vendor dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada portabilitas antar-vendor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data portabilitas antar-vendor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang portabilitas antar-vendor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang portabilitas antar-vendor. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait portabilitas antar-vendor") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait portabilitas antar-vendor" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil portabilitas antar-vendor sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian salah tafsir yang lazim tentang portabilitas antar-vendor. Pada akhir subbab, pembaca sanggup membedakan portabilitas antar-vendor dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang portabilitas antar-vendor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan portabilitas antar-vendor dalam salah tafsir yang lazim tentang portabilitas antar-vendor</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti portabilitas antar-vendor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (portabilitas antar-vendor) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang portabilitas antar-vendor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur portabilitas antar-vendor diringkas oleh pakem kelompok berikut: HMI menampilkan proses dan alarm; historian menyimpan data historis. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi portabilitas antar-vendor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus portabilitas antar-vendor dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada portabilitas antar-vendor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data portabilitas antar-vendor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang portabilitas antar-vendor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang portabilitas antar-vendor. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang portabilitas antar-vendor" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang portabilitas antar-vendor untuk dipakai pada bab berikutnya, "Studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil portabilitas antar-vendor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada portabilitas antar-vendor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang portabilitas antar-vendor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar standar tugas (task) dan model eksekusi; Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi; Penerapan standar tugas (task) dan model eksekusi pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan standar tugas (task) dari model eksekusi dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian standar tugas (task) dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah standar tugas (task) dan model eksekusi, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks standar tugas (task) dan model eksekusi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada standar tugas (task) dan model eksekusi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata yang memuat standar tugas (task): diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada standar tugas (task) dan model eksekusi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada standar tugas (task) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada standar tugas (task) dan model eksekusi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, standar tugas (task) dan model eksekusi meletakkan bekal bagi seluruh rangkaian studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan standar tugas (task) dari model eksekusi dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata</li>
    <li>Pokok hubungan dasar standar tugas (task) pada subbab ini</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah standar tugas (task) dan model eksekusi, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (standar tugas (task); model eksekusi) diurai lebih dulu, sebab kekeliruan pada studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks standar tugas (task) dan model eksekusi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada standar tugas (task) dan model eksekusi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata yang memuat standar tugas (task): diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada standar tugas (task) dan model eksekusi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada standar tugas (task) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada standar tugas (task) dan model eksekusi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Ruang subbab sebelumnya ("Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada standar tugas (task) dan model eksekusi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (siklus scan PLC: baca input, eksekusi logika, tulis output); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai standar tugas (task) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung standar tugas (task) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar tugas (task) dan model eksekusi sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar tugas (task) dan model eksekusi diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar tugas (task) dan model eksekusi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar tugas (task) dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada standar tugas (task) dan model eksekusi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar tugas (task) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar tugas (task) dan model eksekusi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Penerapan standar tugas (task) dan model eksekusi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan standar tugas (task) dan model eksekusi pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar tugas (task) dan model eksekusi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan standar tugas (task) dan model eksekusi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil standar tugas (task) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan standar tugas (task) dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata</li>
    <li>Pokok model eksekusi pada kasus nyata pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: standar tugas (task) dan model eksekusi dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — standar tugas (task); model eksekusi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada standar tugas (task) dan model eksekusi bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal standar tugas (task) dan model eksekusi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata diambil kasus yang memuat standar tugas (task), lalu standar tugas (task) dan model eksekusi dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data standar tugas (task) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga standar tugas (task) dan model eksekusi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Batas keabsahan dan kegagalan model standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada standar tugas (task) dan model eksekusi, kekeliruan khas pembaca adalah tertukar antara standar tugas (task) dan model eksekusi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok standar tugas (task) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata</li>
    <li>Pokok kegagalan model standar tugas (task) pada subbab ini</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar tugas (task) dan model eksekusi sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — standar tugas (task); model eksekusi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar tugas (task) dan model eksekusi diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar tugas (task) dan model eksekusi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar tugas (task) dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada standar tugas (task) dan model eksekusi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar tugas (task) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar tugas (task) dan model eksekusi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Ruang subbab sebelumnya ("Penerapan standar tugas (task) dan model eksekusi pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan standar tugas (task) dan model eksekusi pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar tugas (task) dan model eksekusi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai standar tugas (task) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai standar tugas (task) dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah standar tugas (task) dan model eksekusi, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (standar tugas (task); model eksekusi) diurai lebih dulu, sebab kekeliruan pada studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks standar tugas (task) dan model eksekusi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada standar tugas (task) dan model eksekusi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata yang memuat standar tugas (task): diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada standar tugas (task) dan model eksekusi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada standar tugas (task) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada standar tugas (task) dan model eksekusi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada standar tugas (task) dan model eksekusi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (siklus scan PLC: baca input, eksekusi logika, tulis output); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Pertanyaan terbuka terkait standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan standar tugas (task) dari model eksekusi dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait standar tugas (task) dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah standar tugas (task) dan model eksekusi, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (standar tugas (task); model eksekusi) diurai lebih dulu, sebab kekeliruan pada studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks standar tugas (task) dan model eksekusi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada standar tugas (task) dan model eksekusi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata yang memuat standar tugas (task): diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada standar tugas (task) dan model eksekusi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada standar tugas (task) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada standar tugas (task) dan model eksekusi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: standar tugas (task) dan model eksekusi pada sistem nyata untuk dipakai pada bab berikutnya, "Bukti dan data mengenai kekuatan dan kelemahan tiap bahasa". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Bukti dan data mengenai kekuatan dan kelemahan tiap bahasa</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui mekanisme kekuatan dan kelemahan tiap bahasa langkah demi langkah; Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata; Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa; Salah tafsir yang lazim mengenai kekuatan dan kelemahan tiap bahasa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai kekuatan dan kelemahan tiap bahasa sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme kekuatan dan kelemahan tiap bahasa langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian bukti dan data mengenai kekuatan dan kelemahan tiap bahasa. Pada akhir subbab, pembaca sanggup membedakan kekuatan dari kelemahan tiap bahasa dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai kekuatan dan kelemahan tiap bahasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kekuatan dalam bukti dan data mengenai kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kekuatan dan kelemahan tiap bahasa dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — kekuatan; kelemahan tiap bahasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai kekuatan dan kelemahan tiap bahasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kekuatan dan kelemahan tiap bahasa bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kekuatan dan kelemahan tiap bahasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai kekuatan dan kelemahan tiap bahasa diambil kasus yang memuat kekuatan, lalu kekuatan dan kelemahan tiap bahasa dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kekuatan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kekuatan dan kelemahan tiap bahasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai kekuatan dan kelemahan tiap bahasa dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kekuatan dan kelemahan tiap bahasa meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai kekuatan dan kelemahan tiap bahasa. Ke depan, hasilnya diteruskan ke "Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai kekuatan dan kelemahan tiap bahasa dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kekuatan dan kelemahan tiap bahasa, kekeliruan khas pembaca adalah tertukar antara kekuatan dan kelemahan tiap bahasa, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian bukti dan data mengenai kekuatan dan kelemahan tiap bahasa. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kekuatan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kekuatan dalam bukti dan data mengenai kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kekuatan dan kelemahan tiap bahasa sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Unsur istilah yang menyusunnya (kekuatan; kelemahan tiap bahasa) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai kekuatan dan kelemahan tiap bahasa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kekuatan dan kelemahan tiap bahasa diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kekuatan dan kelemahan tiap bahasa pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kekuatan dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada kekuatan dan kelemahan tiap bahasa, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kekuatan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kekuatan dan kelemahan tiap bahasa dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Mekanisme kekuatan dan kelemahan tiap bahasa langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kekuatan dan kelemahan tiap bahasa langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kekuatan dan kelemahan tiap bahasa sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kekuatan dan kelemahan tiap bahasa rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai kekuatan dan kelemahan tiap bahasa. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian bukti dan data mengenai kekuatan dan kelemahan tiap bahasa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kekuatan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kegagalan model kekuatan pada subbab ini</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kekuatan dan kelemahan tiap bahasa dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — data akurasi di bawah 95% membuat keluaran perencanaan kacau. Pembaca dikenalkan pada kosakata pokoknya — kekuatan; kelemahan tiap bahasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai kekuatan dan kelemahan tiap bahasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kekuatan dan kelemahan tiap bahasa bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kekuatan dan kelemahan tiap bahasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai kekuatan dan kelemahan tiap bahasa diambil kasus yang memuat kekuatan, lalu kekuatan dan kelemahan tiap bahasa dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kekuatan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kekuatan dan kelemahan tiap bahasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kekuatan dan kelemahan tiap bahasa pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai kekuatan dan kelemahan tiap bahasa dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian bukti dan data mengenai kekuatan dan kelemahan tiap bahasa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kekuatan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kekuatan dalam bukti dan data mengenai kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kekuatan dan kelemahan tiap bahasa, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — kekuatan; kelemahan tiap bahasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai kekuatan dan kelemahan tiap bahasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kekuatan dan kelemahan tiap bahasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai kekuatan dan kelemahan tiap bahasa yang memuat kekuatan: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada kekuatan dan kelemahan tiap bahasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kekuatan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai kekuatan dan kelemahan tiap bahasa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa") dan subbab berikutnya ("Pertanyaan terbuka terkait kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kekuatan dan kelemahan tiap bahasa ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian bukti dan data mengenai kekuatan dan kelemahan tiap bahasa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kekuatan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kekuatan dalam bukti dan data mengenai kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kekuatan dan kelemahan tiap bahasa, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — kekuatan; kelemahan tiap bahasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai kekuatan dan kelemahan tiap bahasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kekuatan dan kelemahan tiap bahasa.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai kekuatan dan kelemahan tiap bahasa yang memuat kekuatan: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada kekuatan dan kelemahan tiap bahasa baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kekuatan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kekuatan dan kelemahan tiap bahasa, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai kekuatan dan kelemahan tiap bahasa dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kekuatan dan kelemahan tiap bahasa") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam kekuatan dan kelemahan tiap bahasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kekuatan dan kelemahan tiap bahasa secara tepat dalam rangkaian bukti dan data mengenai kekuatan dan kelemahan tiap bahasa. Pada akhir subbab, pembaca sanggup membedakan kekuatan dari kelemahan tiap bahasa dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai kekuatan dan kelemahan tiap bahasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kekuatan dalam bukti dan data mengenai kekuatan dan kelemahan tiap bahasa</li>
    <li>Pokok kelemahan tiap bahasa pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kekuatan dan kelemahan tiap bahasa dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — kekuatan; kelemahan tiap bahasa — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai kekuatan dan kelemahan tiap bahasa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kekuatan dan kelemahan tiap bahasa bertumpu pada pakem kelompok ini: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kekuatan dan kelemahan tiap bahasa dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai kekuatan dan kelemahan tiap bahasa diambil kasus yang memuat kekuatan, lalu kekuatan dan kelemahan tiap bahasa dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kekuatan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kekuatan dan kelemahan tiap bahasa harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai kekuatan dan kelemahan tiap bahasa. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kekuatan dan kelemahan tiap bahasa") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kekuatan dan kelemahan tiap bahasa" sebagai bekal masuk; tanpa bekal itu, kekuatan dan kelemahan tiap bahasa kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai kekuatan dan kelemahan tiap bahasa untuk dipakai pada bab berikutnya, "Mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD)". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai kekuatan dan kelemahan tiap bahasa dengan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian lima bahasa: ladder diagram (LD), function block diagram (FBD) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar lima bahasa: ladder diagram (LD), function block diagram (FBD); Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD); Penerapan lima bahasa: ladder diagram (LD), function block diagram (FBD) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian lima bahasa: ladder diagram (LD), function block diagram (FBD) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil lima bahasa: ladder diagram (LD) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian lima bahasa: ladder diagram (LD) dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok function block diagram (FBD) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lima bahasa: ladder diagram (LD), function block diagram (FBD), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (lima bahasa: ladder diagram (LD); function block diagram (FBD)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lima bahasa: ladder diagram (LD), function block diagram (FBD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lima bahasa: ladder diagram (LD), function block diagram (FBD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD) yang memuat lima bahasa: ladder diagram (LD): diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada lima bahasa: ladder diagram (LD), function block diagram (FBD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lima bahasa: ladder diagram (LD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lima bahasa: ladder diagram (LD), function block diagram (FBD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, lima bahasa: ladder diagram (LD), function block diagram (FBD) meletakkan bekal bagi seluruh rangkaian mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar lima bahasa: ladder diagram (LD), function block diagram (FBD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar lima bahasa: ladder diagram (LD), function block diagram (FBD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lima bahasa: ladder diagram (LD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok hubungan dasar lima bahasa: ladder diagram (LD) pada subbab ini</li>
    <li>Pokok function block diagram (FBD) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — lima bahasa: ladder diagram (LD); function block diagram (FBD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lima bahasa: ladder diagram (LD), function block diagram (FBD) diringkas oleh pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lima bahasa: ladder diagram (LD), function block diagram (FBD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lima bahasa: ladder diagram (LD) dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada lima bahasa: ladder diagram (LD), function block diagram (FBD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lima bahasa: ladder diagram (LD) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lima bahasa: ladder diagram (LD), function block diagram (FBD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab sebelumnya ("Pengertian lima bahasa: ladder diagram (LD), function block diagram (FBD) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian lima bahasa: ladder diagram (LD), function block diagram (FBD) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada lima bahasa: ladder diagram (LD), function block diagram (FBD) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil lima bahasa: ladder diagram (LD) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung lima bahasa: ladder diagram (LD) pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lima bahasa: ladder diagram (LD), function block diagram (FBD) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — lima bahasa: ladder diagram (LD); function block diagram (FBD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lima bahasa: ladder diagram (LD), function block diagram (FBD) bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lima bahasa: ladder diagram (LD), function block diagram (FBD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD) diambil kasus yang memuat lima bahasa: ladder diagram (LD), lalu lima bahasa: ladder diagram (LD), function block diagram (FBD) dikerjakan mengikuti pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lima bahasa: ladder diagram (LD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lima bahasa: ladder diagram (LD), function block diagram (FBD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar lima bahasa: ladder diagram (LD), function block diagram (FBD)") dan subbab berikutnya ("Penerapan lima bahasa: ladder diagram (LD), function block diagram (FBD) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar lima bahasa: ladder diagram (LD), function block diagram (FBD)" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan lima bahasa: ladder diagram (LD), function block diagram (FBD) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD) dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan lima bahasa: ladder diagram (LD), function block diagram (FBD) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Pada akhir subbab, pembaca sanggup membedakan lima bahasa: ladder diagram (LD) dari function block diagram (FBD) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan lima bahasa: ladder diagram (LD) dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok function block diagram (FBD) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lima bahasa: ladder diagram (LD), function block diagram (FBD), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — lima bahasa: ladder diagram (LD); function block diagram (FBD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lima bahasa: ladder diagram (LD), function block diagram (FBD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lima bahasa: ladder diagram (LD), function block diagram (FBD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD) yang memuat lima bahasa: ladder diagram (LD): diketahui dan ditanyakan ditulis lebih dulu, pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat diterapkan pada lima bahasa: ladder diagram (LD), function block diagram (FBD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lima bahasa: ladder diagram (LD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lima bahasa: ladder diagram (LD), function block diagram (FBD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada lima bahasa: ladder diagram (LD), function block diagram (FBD) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lima bahasa: ladder diagram (LD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok kegagalan model lima bahasa: ladder diagram (LD) pada subbab ini</li>
    <li>Pokok function block diagram (FBD) pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — lima bahasa: ladder diagram (LD); function block diagram (FBD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lima bahasa: ladder diagram (LD), function block diagram (FBD) diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lima bahasa: ladder diagram (LD), function block diagram (FBD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lima bahasa: ladder diagram (LD) dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada lima bahasa: ladder diagram (LD), function block diagram (FBD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lima bahasa: ladder diagram (LD) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lima bahasa: ladder diagram (LD), function block diagram (FBD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab sebelumnya ("Penerapan lima bahasa: ladder diagram (LD), function block diagram (FBD) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan lima bahasa: ladder diagram (LD), function block diagram (FBD) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan lima bahasa: ladder diagram (LD), function block diagram (FBD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan lima bahasa: ladder diagram (LD), function block diagram (FBD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Pada akhir subbab, pembaca sanggup membedakan lima bahasa: ladder diagram (LD) dari function block diagram (FBD) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan lima bahasa: ladder diagram (LD) dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok function block diagram (FBD) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lima bahasa: ladder diagram (LD), function block diagram (FBD) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (lima bahasa: ladder diagram (LD); function block diagram (FBD)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lima bahasa: ladder diagram (LD), function block diagram (FBD) bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lima bahasa: ladder diagram (LD), function block diagram (FBD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD) diambil kasus yang memuat lima bahasa: ladder diagram (LD), lalu lima bahasa: ladder diagram (LD), function block diagram (FBD) dikerjakan mengikuti pakem siklus scan PLC: baca input, eksekusi logika, tulis output sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lima bahasa: ladder diagram (LD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lima bahasa: ladder diagram (LD), function block diagram (FBD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD) untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan mekanisme di balik lima bahasa: ladder diagram (LD), function block diagram (FBD) dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada lima bahasa: ladder diagram (LD), function block diagram (FBD), kekeliruan khas pembaca adalah tertukar antara lima bahasa: ladder diagram (LD) dan function block diagram (FBD), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat; Salah tafsir yang lazim mengenai standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat; Perbandingan dengan pendekatan lain dalam standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Pada akhir subbab, pembaca sanggup membedakan standar IEC 61131-3:2013 (edisi 3 dari 2013): arsitektur perangkat dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian standar IEC 61131-3:2013 (edisi 3 dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat</li>
    <li>Pokok 2013): arsitektur perangkat pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Istilah penyusunnya — standar IEC 61131-3:2013 (edisi 3; 2013): arsitektur perangkat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat yang memuat standar IEC 61131-3:2013 (edisi 3: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada standar IEC 61131-3:2013 (edisi 3 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil standar IEC 61131-3:2013 (edisi 3 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat</li>
    <li>Pokok kegagalan model standar IEC 61131-3:2013 (edisi 3 pada subbab ini</li>
    <li>Pokok 2013): arsitektur perangkat pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Istilah penyusunnya — standar IEC 61131-3:2013 (edisi 3; 2013): arsitektur perangkat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar IEC 61131-3:2013 (edisi 3 dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar IEC 61131-3:2013 (edisi 3 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Ruang subbab sebelumnya ("Pengertian standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Pada akhir subbab, pembaca sanggup membedakan standar IEC 61131-3:2013 (edisi 3 dari 2013): arsitektur perangkat dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai standar IEC 61131-3:2013 (edisi 3 dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat</li>
    <li>Pokok 2013): arsitektur perangkat pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Istilah penyusunnya — standar IEC 61131-3:2013 (edisi 3; 2013): arsitektur perangkat — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar IEC 61131-3:2013 (edisi 3 dari awal sampai akhir: rumusan soal, penerapan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau pada standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar IEC 61131-3:2013 (edisi 3 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat" sebagai bekal masuk; tanpa bekal itu, standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem interlock dan relai keselamatan terpisah dari logika proses biasa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai standar IEC 61131-3:2013 (edisi 3 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam standar IEC 61131-3:2013 (edisi 3 dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat</li>
    <li>Pokok 2013): arsitektur perangkat pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — standar IEC 61131-3:2013 (edisi 3; 2013): arsitektur perangkat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar IEC 61131-3:2013 (edisi 3 dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar IEC 61131-3:2013 (edisi 3 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat") dan subbab berikutnya ("Sintesis sementara mengenai standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat" sebagai bekal masuk; tanpa bekal itu, standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai standar IEC 61131-3:2013 (edisi 3 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai standar IEC 61131-3:2013 (edisi 3 dalam sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat</li>
    <li>Pokok 2013): arsitektur perangkat pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Pembaca dikenalkan pada kosakata pokoknya — standar IEC 61131-3:2013 (edisi 3; 2013): arsitektur perangkat — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat yang memuat standar IEC 61131-3:2013 (edisi 3: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada standar IEC 61131-3:2013 (edisi 3 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat" sebagai bekal masuk; tanpa bekal itu, standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang standar IEC 61131-3:2013 (edisi 3, 2013): arsitektur perangkat untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar portabilitas antar-vendor". Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pertanyaan terbuka seputar portabilitas antar-vendor</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui mekanisme portabilitas antar-vendor langkah demi langkah; Batas keabsahan dan kegagalan model portabilitas antar-vendor; Salah tafsir yang lazim mengenai portabilitas antar-vendor; Pertanyaan terbuka terkait portabilitas antar-vendor. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar portabilitas antar-vendor sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme portabilitas antar-vendor langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian pertanyaan terbuka seputar portabilitas antar-vendor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok portabilitas antar-vendor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme portabilitas antar-vendor langkah demi langkah dalam pertanyaan terbuka seputar portabilitas antar-vendor</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti portabilitas antar-vendor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Unsur istilah yang menyusunnya (portabilitas antar-vendor) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar portabilitas antar-vendor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur portabilitas antar-vendor diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi portabilitas antar-vendor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus portabilitas antar-vendor dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada portabilitas antar-vendor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data portabilitas antar-vendor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang portabilitas antar-vendor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar portabilitas antar-vendor. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, portabilitas antar-vendor meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar portabilitas antar-vendor. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil portabilitas antar-vendor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada portabilitas antar-vendor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar portabilitas antar-vendor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian pertanyaan terbuka seputar portabilitas antar-vendor. Pada akhir subbab, pembaca sanggup membedakan portabilitas antar-vendor dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar portabilitas antar-vendor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar portabilitas antar-vendor</li>
    <li>Pokok kegagalan model portabilitas antar-vendor pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: portabilitas antar-vendor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Istilah penyusunnya — portabilitas antar-vendor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar portabilitas antar-vendor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada portabilitas antar-vendor bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal portabilitas antar-vendor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar portabilitas antar-vendor diambil kasus yang memuat portabilitas antar-vendor, lalu portabilitas antar-vendor dikerjakan mengikuti pakem HMI menampilkan proses dan alarm; historian menyimpan data historis sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data portabilitas antar-vendor dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga portabilitas antar-vendor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar portabilitas antar-vendor dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme portabilitas antar-vendor langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme portabilitas antar-vendor langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar portabilitas antar-vendor dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian pertanyaan terbuka seputar portabilitas antar-vendor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok portabilitas antar-vendor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai portabilitas antar-vendor dalam pertanyaan terbuka seputar portabilitas antar-vendor</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah portabilitas antar-vendor, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Pembaca dikenalkan pada kosakata pokoknya — portabilitas antar-vendor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar portabilitas antar-vendor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks portabilitas antar-vendor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada portabilitas antar-vendor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar portabilitas antar-vendor yang memuat portabilitas antar-vendor: diketahui dan ditanyakan ditulis lebih dulu, pakem HMI menampilkan proses dan alarm; historian menyimpan data historis diterapkan pada portabilitas antar-vendor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada portabilitas antar-vendor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada portabilitas antar-vendor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar portabilitas antar-vendor. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model portabilitas antar-vendor") dan subbab berikutnya ("Pertanyaan terbuka terkait portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model portabilitas antar-vendor" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem siklus scan PLC: baca input, eksekusi logika, tulis output dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada portabilitas antar-vendor ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian pertanyaan terbuka seputar portabilitas antar-vendor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai portabilitas antar-vendor — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait portabilitas antar-vendor dalam pertanyaan terbuka seputar portabilitas antar-vendor</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: portabilitas antar-vendor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — portabilitas antar-vendor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar portabilitas antar-vendor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada portabilitas antar-vendor bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal portabilitas antar-vendor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar portabilitas antar-vendor diambil kasus yang memuat portabilitas antar-vendor, lalu portabilitas antar-vendor dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data portabilitas antar-vendor dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga portabilitas antar-vendor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar portabilitas antar-vendor. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai portabilitas antar-vendor") dan subbab berikutnya ("Sejarah singkat pemahaman tentang portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai portabilitas antar-vendor" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar portabilitas antar-vendor dengan pakem interlock dan relai keselamatan terpisah dari logika proses biasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian pertanyaan terbuka seputar portabilitas antar-vendor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok portabilitas antar-vendor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang portabilitas antar-vendor dalam pertanyaan terbuka seputar portabilitas antar-vendor</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti portabilitas antar-vendor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — portabilitas antar-vendor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar portabilitas antar-vendor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur portabilitas antar-vendor diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi portabilitas antar-vendor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus portabilitas antar-vendor dari awal sampai akhir: rumusan soal, penerapan pakem interlock dan relai keselamatan terpisah dari logika proses biasa pada portabilitas antar-vendor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data portabilitas antar-vendor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang portabilitas antar-vendor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar portabilitas antar-vendor. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait portabilitas antar-vendor" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar portabilitas antar-vendor untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD)". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem siklus scan PLC: baca input, eksekusi logika, tulis output; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil portabilitas antar-vendor sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui mekanisme lima bahasa: ladder diagram (LD), function block diagram (FBD) langkah demi langkah; Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD); Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD); Salah tafsir yang lazim mengenai lima bahasa: ladder diagram (LD), function block diagram (FBD). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme lima bahasa: ladder diagram (LD), function block diagram (FBD) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Pada akhir subbab, pembaca sanggup membedakan lima bahasa: ladder diagram (LD) dari function block diagram (FBD) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme lima bahasa: ladder diagram (LD) dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok function block diagram (FBD) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lima bahasa: ladder diagram (LD), function block diagram (FBD) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (lima bahasa: ladder diagram (LD); function block diagram (FBD)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lima bahasa: ladder diagram (LD), function block diagram (FBD) bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lima bahasa: ladder diagram (LD), function block diagram (FBD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD) diambil kasus yang memuat lima bahasa: ladder diagram (LD), lalu lima bahasa: ladder diagram (LD), function block diagram (FBD) dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lima bahasa: ladder diagram (LD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lima bahasa: ladder diagram (LD), function block diagram (FBD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, lima bahasa: ladder diagram (LD), function block diagram (FBD) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD) dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada lima bahasa: ladder diagram (LD), function block diagram (FBD), kekeliruan khas pembaca adalah tertukar antara lima bahasa: ladder diagram (LD) dan function block diagram (FBD), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lima bahasa: ladder diagram (LD) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung lima bahasa: ladder diagram (LD) pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (lima bahasa: ladder diagram (LD); function block diagram (FBD)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lima bahasa: ladder diagram (LD), function block diagram (FBD) diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lima bahasa: ladder diagram (LD), function block diagram (FBD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lima bahasa: ladder diagram (LD) dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada lima bahasa: ladder diagram (LD), function block diagram (FBD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lima bahasa: ladder diagram (LD) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lima bahasa: ladder diagram (LD), function block diagram (FBD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab sebelumnya ("Mekanisme lima bahasa: ladder diagram (LD), function block diagram (FBD) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme lima bahasa: ladder diagram (LD), function block diagram (FBD) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Pada akhir subbab, pembaca sanggup membedakan lima bahasa: ladder diagram (LD) dari function block diagram (FBD) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok kegagalan model lima bahasa: ladder diagram (LD) pada subbab ini</li>
    <li>Pokok function block diagram (FBD) pada subbab ini</li>
    <li>Kerangka: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — lima bahasa: ladder diagram (LD); function block diagram (FBD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lima bahasa: ladder diagram (LD), function block diagram (FBD) diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lima bahasa: ladder diagram (LD), function block diagram (FBD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lima bahasa: ladder diagram (LD) dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada lima bahasa: ladder diagram (LD), function block diagram (FBD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lima bahasa: ladder diagram (LD) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lima bahasa: ladder diagram (LD), function block diagram (FBD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung lima bahasa: ladder diagram (LD), function block diagram (FBD)" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai lima bahasa: ladder diagram (LD), function block diagram (FBD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai lima bahasa: ladder diagram (LD), function block diagram (FBD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Pada akhir subbab, pembaca sanggup membedakan lima bahasa: ladder diagram (LD) dari function block diagram (FBD) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai lima bahasa: ladder diagram (LD) dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok function block diagram (FBD) pada subbab ini</li>
    <li>Kerangka: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lima bahasa: ladder diagram (LD), function block diagram (FBD), dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — lima bahasa: ladder diagram (LD); function block diagram (FBD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lima bahasa: ladder diagram (LD), function block diagram (FBD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lima bahasa: ladder diagram (LD), function block diagram (FBD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD) yang memuat lima bahasa: ladder diagram (LD): diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada lima bahasa: ladder diagram (LD), function block diagram (FBD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lima bahasa: ladder diagram (LD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lima bahasa: ladder diagram (LD), function block diagram (FBD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)") dan subbab berikutnya ("Pertanyaan terbuka terkait lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model lima bahasa: ladder diagram (LD), function block diagram (FBD)" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait lima bahasa: ladder diagram (LD), function block diagram (FBD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada lima bahasa: ladder diagram (LD), function block diagram (FBD) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait lima bahasa: ladder diagram (LD), function block diagram (FBD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil lima bahasa: ladder diagram (LD) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait lima bahasa: ladder diagram (LD) dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok function block diagram (FBD) pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — lima bahasa: ladder diagram (LD); function block diagram (FBD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lima bahasa: ladder diagram (LD), function block diagram (FBD) diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lima bahasa: ladder diagram (LD), function block diagram (FBD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lima bahasa: ladder diagram (LD) dari awal sampai akhir: rumusan soal, penerapan pakem siklus scan PLC: baca input, eksekusi logika, tulis output pada lima bahasa: ladder diagram (LD), function block diagram (FBD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lima bahasa: ladder diagram (LD) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lima bahasa: ladder diagram (LD), function block diagram (FBD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai lima bahasa: ladder diagram (LD), function block diagram (FBD)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai lima bahasa: ladder diagram (LD), function block diagram (FBD)" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang lima bahasa: ladder diagram (LD), function block diagram (FBD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lima bahasa: ladder diagram (LD), function block diagram (FBD) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang lima bahasa: ladder diagram (LD), function block diagram (FBD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lima bahasa: ladder diagram (LD), function block diagram (FBD) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lima bahasa: ladder diagram (LD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang lima bahasa: ladder diagram (LD) dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD)</li>
    <li>Pokok function block diagram (FBD) pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lima bahasa: ladder diagram (LD), function block diagram (FBD) dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (lima bahasa: ladder diagram (LD); function block diagram (FBD)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lima bahasa: ladder diagram (LD), function block diagram (FBD) bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lima bahasa: ladder diagram (LD), function block diagram (FBD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD) diambil kasus yang memuat lima bahasa: ladder diagram (LD), lalu lima bahasa: ladder diagram (LD), function block diagram (FBD) dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lima bahasa: ladder diagram (LD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lima bahasa: ladder diagram (LD), function block diagram (FBD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait lima bahasa: ladder diagram (LD), function block diagram (FBD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait lima bahasa: ladder diagram (LD), function block diagram (FBD)" sebagai bekal masuk; tanpa bekal itu, lima bahasa: ladder diagram (LD), function block diagram (FBD) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD) untuk dipakai pada bab berikutnya, "Keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada lima bahasa: ladder diagram (LD), function block diagram (FBD) dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi; Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi; Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan standar tugas (task) dari model eksekusi dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian standar tugas (task) dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: siklus scan PLC: baca input, eksekusi logika, tulis output; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah standar tugas (task) dan model eksekusi, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (standar tugas (task); model eksekusi) diurai lebih dulu, sebab kekeliruan pada keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks standar tugas (task) dan model eksekusi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada standar tugas (task) dan model eksekusi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini yang memuat standar tugas (task): diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada standar tugas (task) dan model eksekusi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada standar tugas (task) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada standar tugas (task) dan model eksekusi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, standar tugas (task) dan model eksekusi meletakkan bekal bagi seluruh rangkaian keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan standar tugas (task) dari model eksekusi dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung standar tugas (task) pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar tugas (task) dan model eksekusi sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — standar tugas (task); model eksekusi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar tugas (task) dan model eksekusi diringkas oleh pakem kelompok berikut: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar tugas (task) dan model eksekusi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar tugas (task) dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada standar tugas (task) dan model eksekusi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar tugas (task) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar tugas (task) dan model eksekusi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar tugas (task) dan model eksekusi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil standar tugas (task) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai standar tugas (task) dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: standar tugas (task) dan model eksekusi dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — standar tugas (task); model eksekusi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada standar tugas (task) dan model eksekusi bertumpu pada pakem kelompok ini: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal standar tugas (task) dan model eksekusi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini diambil kasus yang memuat standar tugas (task), lalu standar tugas (task) dan model eksekusi dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data standar tugas (task) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga standar tugas (task) dan model eksekusi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada standar tugas (task) dan model eksekusi, kekeliruan khas pembaca adalah tertukar antara standar tugas (task) dan model eksekusi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil standar tugas (task) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang standar tugas (task) dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: standar tugas (task) dan model eksekusi dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada standar tugas (task) dan model eksekusi bertumpu pada pakem kelompok ini: HMI menampilkan proses dan alarm; historian menyimpan data historis. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal standar tugas (task) dan model eksekusi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini diambil kasus yang memuat standar tugas (task), lalu standar tugas (task) dan model eksekusi dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data standar tugas (task) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga standar tugas (task) dan model eksekusi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan standar tugas (task) dari model eksekusi dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan standar tugas (task) dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: interlock dan relai keselamatan terpisah dari logika proses biasa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar tugas (task) dan model eksekusi sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar tugas (task) dan model eksekusi diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar tugas (task) dan model eksekusi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar tugas (task) dari awal sampai akhir: rumusan soal, penerapan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC pada standar tugas (task) dan model eksekusi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar tugas (task) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar tugas (task) dan model eksekusi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar tugas (task) dan model eksekusi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada standar tugas (task) dan model eksekusi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai standar tugas (task) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam standar tugas (task) dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: standar tugas (task) dan model eksekusi dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — standar tugas (task); model eksekusi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada standar tugas (task) dan model eksekusi bertumpu pada pakem kelompok ini: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal standar tugas (task) dan model eksekusi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini diambil kasus yang memuat standar tugas (task), lalu standar tugas (task) dan model eksekusi dikerjakan mengikuti pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data standar tugas (task) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga standar tugas (task) dan model eksekusi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan keterkaitan standar tugas (task) dan model eksekusi dengan bahasan lain di buku ini dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini; Mekanisme standar tugas (task) dan model eksekusi langkah demi langkah; Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi; Teknik pengukuran yang terkait dengan standar tugas (task) dan model eksekusi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Pada akhir subbab, pembaca sanggup membedakan standar tugas (task) dari model eksekusi dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian standar tugas (task) dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah standar tugas (task) dan model eksekusi, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Unsur istilah yang menyusunnya (standar tugas (task); model eksekusi) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks standar tugas (task) dan model eksekusi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada standar tugas (task) dan model eksekusi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi yang memuat standar tugas (task): diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada standar tugas (task) dan model eksekusi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada standar tugas (task) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada standar tugas (task) dan model eksekusi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Ruang subbab berikutnya ("Mekanisme standar tugas (task) dan model eksekusi langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, standar tugas (task) dan model eksekusi meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Ke depan, hasilnya diteruskan ke "Mekanisme standar tugas (task) dan model eksekusi langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme standar tugas (task) dan model eksekusi langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil standar tugas (task) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme standar tugas (task) dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah standar tugas (task) dan model eksekusi, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Pembaca dikenalkan pada kosakata pokoknya — standar tugas (task); model eksekusi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks standar tugas (task) dan model eksekusi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada standar tugas (task) dan model eksekusi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi yang memuat standar tugas (task): diketahui dan ditanyakan ditulis lebih dulu, pakem interlock dan relai keselamatan terpisah dari logika proses biasa diterapkan pada standar tugas (task) dan model eksekusi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada standar tugas (task) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada standar tugas (task) dan model eksekusi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Ruang subbab sebelumnya ("Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian standar tugas (task) dan model eksekusi dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada standar tugas (task) dan model eksekusi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok standar tugas (task) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang standar tugas (task) dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: standar tugas (task) dan model eksekusi dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — standar tugas (task); model eksekusi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada standar tugas (task) dan model eksekusi bertumpu pada pakem kelompok ini: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal standar tugas (task) dan model eksekusi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi diambil kasus yang memuat standar tugas (task), lalu standar tugas (task) dan model eksekusi dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data standar tugas (task) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga standar tugas (task) dan model eksekusi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme standar tugas (task) dan model eksekusi langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme standar tugas (task) dan model eksekusi langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi dengan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai standar tugas (task) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan standar tugas (task) dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; kerangka kerja terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti standar tugas (task) dan model eksekusi sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — standar tugas (task); model eksekusi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur standar tugas (task) dan model eksekusi diringkas oleh pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi standar tugas (task) dan model eksekusi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus standar tugas (task) dari awal sampai akhir: rumusan soal, penerapan pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat pada standar tugas (task) dan model eksekusi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data standar tugas (task) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang standar tugas (task) dan model eksekusi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam standar tugas (task) dan model eksekusi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil standar tugas (task) dan model eksekusi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada standar tugas (task) dan model eksekusi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam standar tugas (task) dan model eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan standar tugas (task) dan model eksekusi secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok standar tugas (task) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam standar tugas (task) dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi</li>
    <li>Pokok model eksekusi pada subbab ini</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; dimensi hitung terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: standar tugas (task) dan model eksekusi dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — siklus scan PLC: baca input, eksekusi logika, tulis output. Istilah penyusunnya — standar tugas (task); model eksekusi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada standar tugas (task) dan model eksekusi bertumpu pada pakem kelompok ini: interlock dan relai keselamatan terpisah dari logika proses biasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal standar tugas (task) dan model eksekusi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi diambil kasus yang memuat standar tugas (task), lalu standar tugas (task) dan model eksekusi dikerjakan mengikuti pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data standar tugas (task) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga standar tugas (task) dan model eksekusi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan standar tugas (task) dan model eksekusi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan standar tugas (task) dan model eksekusi" sebagai bekal masuk; tanpa bekal itu, standar tugas (task) dan model eksekusi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang portabilitas antar-vendor". Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada standar tugas (task) dan model eksekusi dengan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sejarah perkembangan pemahaman tentang portabilitas antar-vendor</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui penerapan portabilitas antar-vendor pada kasus nyata; Salah tafsir yang lazim mengenai portabilitas antar-vendor; Pertanyaan terbuka terkait portabilitas antar-vendor; Sejarah singkat pemahaman tentang portabilitas antar-vendor. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang portabilitas antar-vendor sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan portabilitas antar-vendor pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil portabilitas antar-vendor dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan portabilitas antar-vendor pada kasus nyata dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah portabilitas antar-vendor, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — portabilitas antar-vendor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang portabilitas antar-vendor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks portabilitas antar-vendor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada portabilitas antar-vendor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang portabilitas antar-vendor yang memuat portabilitas antar-vendor: diketahui dan ditanyakan ditulis lebih dulu, pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau diterapkan pada portabilitas antar-vendor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada portabilitas antar-vendor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada portabilitas antar-vendor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, portabilitas antar-vendor meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada portabilitas antar-vendor ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok portabilitas antar-vendor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai portabilitas antar-vendor dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; kerangka kerja terkait: data akurasi di bawah 95% membuat keluaran perencanaan kacau</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti portabilitas antar-vendor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Istilah penyusunnya — portabilitas antar-vendor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur portabilitas antar-vendor diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi portabilitas antar-vendor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus portabilitas antar-vendor dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada portabilitas antar-vendor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data portabilitas antar-vendor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang portabilitas antar-vendor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Ruang subbab sebelumnya ("Penerapan portabilitas antar-vendor pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan portabilitas antar-vendor pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil portabilitas antar-vendor sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada portabilitas antar-vendor rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem siklus scan PLC: baca input, eksekusi logika, tulis output, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Pada akhir subbab, pembaca sanggup membedakan portabilitas antar-vendor dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait portabilitas antar-vendor dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: portabilitas antar-vendor dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — HMI menampilkan proses dan alarm; historian menyimpan data historis. Pembaca dikenalkan pada kosakata pokoknya — portabilitas antar-vendor — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang portabilitas antar-vendor, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada portabilitas antar-vendor bertumpu pada pakem kelompok ini: siklus scan PLC: baca input, eksekusi logika, tulis output. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal portabilitas antar-vendor dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang portabilitas antar-vendor diambil kasus yang memuat portabilitas antar-vendor, lalu portabilitas antar-vendor dikerjakan mengikuti pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data portabilitas antar-vendor dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga portabilitas antar-vendor harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai portabilitas antar-vendor") dan subbab berikutnya ("Sejarah singkat pemahaman tentang portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai portabilitas antar-vendor" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang portabilitas antar-vendor dengan pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok portabilitas antar-vendor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang portabilitas antar-vendor dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor</li>
    <li>Kerangka: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC; kerangka kerja terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah portabilitas antar-vendor, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: interlock dan relai keselamatan terpisah dari logika proses biasa. Unsur istilah yang menyusunnya (portabilitas antar-vendor) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang portabilitas antar-vendor umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks portabilitas antar-vendor.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada portabilitas antar-vendor, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang portabilitas antar-vendor yang memuat portabilitas antar-vendor: diketahui dan ditanyakan ditulis lebih dulu, pakem IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC diterapkan pada portabilitas antar-vendor baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada portabilitas antar-vendor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada portabilitas antar-vendor, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait portabilitas antar-vendor") dan subbab berikutnya ("Sintesis sementara mengenai portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait portabilitas antar-vendor" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai portabilitas antar-vendor", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem HMI menampilkan proses dan alarm; historian menyimpan data historis dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai portabilitas antar-vendor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan portabilitas antar-vendor secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai portabilitas antar-vendor — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai portabilitas antar-vendor dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor</li>
    <li>Kerangka: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dimensi hitung terkait: SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti portabilitas antar-vendor sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Istilah penyusunnya — portabilitas antar-vendor — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur portabilitas antar-vendor diringkas oleh pakem kelompok berikut: siklus scan PLC: baca input, eksekusi logika, tulis output. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi portabilitas antar-vendor pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus portabilitas antar-vendor dari awal sampai akhir: rumusan soal, penerapan pakem HMI menampilkan proses dan alarm; historian menyimpan data historis pada portabilitas antar-vendor, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data portabilitas antar-vendor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang portabilitas antar-vendor dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang portabilitas antar-vendor. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang portabilitas antar-vendor") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang portabilitas antar-vendor" sebagai bekal masuk; tanpa bekal itu, portabilitas antar-vendor kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang portabilitas antar-vendor untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL". Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil portabilitas antar-vendor sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok PLC, SCADA, dan Otomasi Pabrik). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: interlock dan relai keselamatan terpisah dari logika proses biasa; dimensi hitung terkait: Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem interlock dan relai keselamatan terpisah dari logika proses biasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: siklus scan PLC: baca input, eksekusi logika, tulis output</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem data akurasi di bawah 95% membuat keluaran perencanaan kacau dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: HMI menampilkan proses dan alarm; historian menyimpan data historis; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: interlock dan relai keselamatan terpisah dari logika proses biasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Kontrol Mekatronika dan Robotika ditopang oleh pakem HMI menampilkan proses dan alarm; historian menyimpan data historis; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; dimensi hitung terkait: HMI menampilkan proses dan alarm; historian menyimpan data historis</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok PLC, SCADA, dan Otomasi Pabrik: IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: data akurasi di bawah 95% membuat keluaran perencanaan kacau. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Kontrol Mekatronika dan Robotika, pokok ini bertumpu pada pakem interlock dan relai keselamatan terpisah dari logika proses biasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (data akurasi di bawah 95% membuat keluaran perencanaan kacau); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: data akurasi di bawah 95% membuat keluaran perencanaan kacau; kerangka kerja terkait: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok PLC, SCADA, dan Otomasi Pabrik — IEC 61131-3: lima bahasa LD, FBD, ST, IL, dan SFC. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: PLC mengendalikan real-time di lapangan; SCADA mengawasi keseluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem Modbus, Profinet, dan EtherNet/IP menjembatani antar perangkat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok PLC, SCADA, dan Otomasi Pabrik. Dalam susunan cabang Kontrol Mekatronika dan Robotika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: lima Bahasa Satu Kontroler: IEC 61131-3:2013 — LD, FBD, ST, SFC, dan IL dengan pakem SIL menurut IEC 61511 untuk sistem instrumentasi keselamatan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
