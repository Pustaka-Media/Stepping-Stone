<h1>VLSI Physical Design: Floorplanning hingga GDSII</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Floorplanning; placement; routing; clock tree synthesis; DRC/LVS; GDSII tapeout; signoff flow. TIDAK membahas fabrikasi di foundry (belum dialokasikan — kandidat buku baru)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; dimensi hitung terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem sintesis mengubah RTL menjadi netlist tingkat gerbang diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; kerangka kerja terkait: floorplanning menentukan ukuran die dan rencana daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: floorplanning menentukan ukuran die dan rencana daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII dengan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; kerangka kerja terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (floorplanning menentukan ukuran die dan rencana daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; kerangka kerja terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — floorplanning menentukan ukuran die dan rencana daya. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII dengan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: VLSI Physical Design: Floorplanning hingga GDSII untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami routing". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem analisis waktu statis memeriksa setup dan hold semua jalur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Perbandingan pendekatan dalam memahami routing</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian routing dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar routing; Mekanisme routing langkah demi langkah; Bukti, data, dan contoh pendukung routing. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami routing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian routing dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan routing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami routing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil routing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian routing dalam perbandingan pendekatan dalam memahami routing</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dimensi hitung terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: routing dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — DRC dan LVS adalah gerbang sign-off sebelum tape-out. Istilah penyusunnya — routing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami routing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada routing bertumpu pada pakem kelompok ini: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal routing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami routing diambil kasus yang memuat routing, lalu routing dikerjakan mengikuti pakem floorplanning menentukan ukuran die dan rencana daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data routing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga routing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami routing. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar routing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, routing meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami routing. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar routing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami routing dengan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar routing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan routing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami routing. Pada akhir subbab, pembaca sanggup membedakan routing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami routing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami routing</li>
    <li>Pokok hubungan dasar routing pada subbab ini</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: routing dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — sintesis mengubah RTL menjadi netlist tingkat gerbang. Istilah penyusunnya — routing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami routing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada routing bertumpu pada pakem kelompok ini: floorplanning menentukan ukuran die dan rencana daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal routing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami routing diambil kasus yang memuat routing, lalu routing dikerjakan mengikuti pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data routing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga routing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami routing. Ruang subbab sebelumnya ("Pengertian routing dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme routing langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian routing dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, routing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme routing langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami routing dengan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada routing, kekeliruan khas pembaca adalah tertukar antara routing dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme routing langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan routing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami routing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai routing — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme routing langkah demi langkah dalam perbandingan pendekatan dalam memahami routing</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah routing, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Pembaca dikenalkan pada kosakata pokoknya — routing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami routing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks routing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada routing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami routing yang memuat routing: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada routing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada routing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada routing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami routing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar routing") dan subbab berikutnya ("Bukti, data, dan contoh pendukung routing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar routing" sebagai bekal masuk; tanpa bekal itu, routing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung routing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada routing ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (DRC dan LVS adalah gerbang sign-off sebelum tape-out); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung routing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan routing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami routing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok routing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami routing</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung routing pada subbab ini</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti routing sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: sintesis mengubah RTL menjadi netlist tingkat gerbang. Unsur istilah yang menyusunnya (routing) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami routing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur routing diringkas oleh pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi routing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus routing dari awal sampai akhir: rumusan soal, penerapan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon pada routing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data routing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang routing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami routing. Ruang subbab sebelumnya ("Mekanisme routing langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait routing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme routing langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, routing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait routing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem floorplanning menentukan ukuran die dan rencana daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil routing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait routing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan routing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami routing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil routing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait routing dalam perbandingan pendekatan dalam memahami routing</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; kerangka kerja terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: routing dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — analisis waktu statis memeriksa setup dan hold semua jalur. Unsur istilah yang menyusunnya (routing) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami routing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada routing bertumpu pada pakem kelompok ini: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal routing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami routing diambil kasus yang memuat routing, lalu routing dikerjakan mengikuti pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data routing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga routing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami routing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung routing") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan routing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung routing" sebagai bekal masuk; tanpa bekal itu, routing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan routing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami routing dengan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan routing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan routing secara tepat dalam rangkaian perbandingan pendekatan dalam memahami routing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok routing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan routing dalam perbandingan pendekatan dalam memahami routing</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; dimensi hitung terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah routing, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Istilah penyusunnya — routing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami routing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks routing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada routing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami routing yang memuat routing: diketahui dan ditanyakan ditulis lebih dulu, pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras diterapkan pada routing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada routing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada routing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami routing. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait routing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait routing" sebagai bekal masuk; tanpa bekal itu, routing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami routing untuk dipakai pada bab berikutnya, "Pendalaman: placement". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem sintesis mengubah RTL menjadi netlist tingkat gerbang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada routing ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (analisis waktu statis memeriksa setup dan hold semua jalur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pendalaman: placement</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian placement dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung placement; Penerapan placement pada kasus nyata; Pertanyaan terbuka terkait placement. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: placement sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian placement dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian pendalaman: placement. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil placement dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian placement dalam pendalaman: placement</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; kerangka kerja terkait: floorplanning menentukan ukuran die dan rencana daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti placement sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Pembaca dikenalkan pada kosakata pokoknya — placement — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur placement diringkas oleh pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi placement pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus placement dari awal sampai akhir: rumusan soal, penerapan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon pada placement, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data placement yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang placement dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: placement dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, placement meletakkan bekal bagi seluruh rangkaian pendalaman: placement. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung placement", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil placement sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian pendalaman: placement. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok placement tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: placement</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung placement pada subbab ini</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; kerangka kerja terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah placement, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: sintesis mengubah RTL menjadi netlist tingkat gerbang. Pembaca dikenalkan pada kosakata pokoknya — placement — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks placement.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada placement, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: placement yang memuat placement: diketahui dan ditanyakan ditulis lebih dulu, pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras diterapkan pada placement baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada placement diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada placement, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: placement dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian placement dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan placement pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian placement dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan placement pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan placement pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian pendalaman: placement. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil placement dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan placement pada kasus nyata dalam pendalaman: placement</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: placement dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (placement) diurai lebih dulu, sebab kekeliruan pada pendalaman: placement umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada placement bertumpu pada pakem kelompok ini: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal placement dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: placement diambil kasus yang memuat placement, lalu placement dikerjakan mengikuti pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data placement dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga placement harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: placement. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung placement") dan subbab berikutnya ("Pertanyaan terbuka terkait placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung placement" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait placement", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: placement dengan pakem analisis waktu statis memeriksa setup dan hold semua jalur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada placement, kekeliruan khas pembaca adalah tertukar antara placement dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian pendalaman: placement. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai placement — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait placement dalam pendalaman: placement</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; kerangka kerja terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah placement, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — placement — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: placement. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks placement.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada placement, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: placement yang memuat placement: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis waktu statis memeriksa setup dan hold semua jalur diterapkan pada placement baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada placement diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada placement, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: placement. Ruang subbab sebelumnya ("Penerapan placement pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan placement pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang placement", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem sintesis mengubah RTL menjadi netlist tingkat gerbang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian pendalaman: placement. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok placement tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang placement dalam pendalaman: placement</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: placement dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Unsur istilah yang menyusunnya (placement) diurai lebih dulu, sebab kekeliruan pada pendalaman: placement umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada placement bertumpu pada pakem kelompok ini: sintesis mengubah RTL menjadi netlist tingkat gerbang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal placement dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: placement diambil kasus yang memuat placement, lalu placement dikerjakan mengikuti pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data placement dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga placement harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: placement. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait placement") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait placement" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam placement", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: placement dengan pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian pendalaman: placement. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok placement tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam placement dalam pendalaman: placement</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: placement dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — floorplanning menentukan ukuran die dan rencana daya. Pembaca dikenalkan pada kosakata pokoknya — placement — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada placement bertumpu pada pakem kelompok ini: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal placement dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: placement diambil kasus yang memuat placement, lalu placement dikerjakan mengikuti pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data placement dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga placement harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: placement. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang placement" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: placement untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan GDSII tapeout". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: placement dengan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Contoh penerapan gagasan GDSII tapeout</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui mekanisme GDSII tapeout langkah demi langkah; Bukti, data, dan contoh pendukung GDSII tapeout; Batas keabsahan dan kegagalan model GDSII tapeout; Salah tafsir yang lazim mengenai GDSII tapeout. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan GDSII tapeout sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme GDSII tapeout langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian contoh penerapan gagasan GDSII tapeout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai GDSII tapeout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme GDSII tapeout langkah demi langkah dalam contoh penerapan gagasan GDSII tapeout</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — GDSII tapeout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan GDSII tapeout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan GDSII tapeout. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, GDSII tapeout meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan GDSII tapeout. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada GDSII tapeout rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan GDSII tapeout. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian contoh penerapan gagasan GDSII tapeout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai GDSII tapeout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan GDSII tapeout</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung GDSII tapeout pada subbab ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — GDSII tapeout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan GDSII tapeout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan GDSII tapeout. Ruang subbab sebelumnya ("Mekanisme GDSII tapeout langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme GDSII tapeout langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian contoh penerapan gagasan GDSII tapeout. Pada akhir subbab, pembaca sanggup membedakan GDSII tapeout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan GDSII tapeout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan GDSII tapeout</li>
    <li>Pokok kegagalan model GDSII tapeout pada subbab ini</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; kerangka kerja terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — GDSII tapeout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan GDSII tapeout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem analisis waktu statis memeriksa setup dan hold semua jalur pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan GDSII tapeout. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung GDSII tapeout") dan subbab berikutnya ("Salah tafsir yang lazim mengenai GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian contoh penerapan gagasan GDSII tapeout. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok GDSII tapeout tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai GDSII tapeout dalam contoh penerapan gagasan GDSII tapeout</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: GDSII tapeout dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — GDSII tapeout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan GDSII tapeout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada GDSII tapeout bertumpu pada pakem kelompok ini: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal GDSII tapeout dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan GDSII tapeout diambil kasus yang memuat GDSII tapeout, lalu GDSII tapeout dikerjakan mengikuti pakem analisis waktu statis memeriksa setup dan hold semua jalur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data GDSII tapeout dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga GDSII tapeout harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan GDSII tapeout. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model GDSII tapeout") dan subbab berikutnya ("Sejarah singkat pemahaman tentang GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan GDSII tapeout dengan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada GDSII tapeout, kekeliruan khas pembaca adalah tertukar antara GDSII tapeout dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian contoh penerapan gagasan GDSII tapeout. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil GDSII tapeout dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang GDSII tapeout dalam contoh penerapan gagasan GDSII tapeout</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — GDSII tapeout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan GDSII tapeout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan GDSII tapeout. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai GDSII tapeout") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem analisis waktu statis memeriksa setup dan hold semua jalur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian contoh penerapan gagasan GDSII tapeout. Pada akhir subbab, pembaca sanggup membedakan GDSII tapeout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan GDSII tapeout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan GDSII tapeout dalam contoh penerapan gagasan GDSII tapeout</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; kerangka kerja terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — GDSII tapeout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan GDSII tapeout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan GDSII tapeout. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang GDSII tapeout") dan subbab berikutnya ("Sintesis sementara mengenai GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada GDSII tapeout rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan GDSII tapeout. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian contoh penerapan gagasan GDSII tapeout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai GDSII tapeout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai GDSII tapeout dalam contoh penerapan gagasan GDSII tapeout</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (GDSII tapeout) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan GDSII tapeout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem analisis waktu statis memeriksa setup dan hold semua jalur pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan GDSII tapeout. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan GDSII tapeout untuk dipakai pada bab berikutnya, "GDSII tapeout". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: GDSII tapeout</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian GDSII tapeout dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar GDSII tapeout; Penerapan GDSII tapeout pada kasus nyata; Batas keabsahan dan kegagalan model GDSII tapeout. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan GDSII tapeout sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian GDSII tapeout dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian GDSII tapeout. Pada akhir subbab, pembaca sanggup membedakan GDSII tapeout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam GDSII tapeout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian GDSII tapeout dalam GDSII tapeout</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — GDSII tapeout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam GDSII tapeout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem analisis waktu statis memeriksa setup dan hold semua jalur pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam GDSII tapeout. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, GDSII tapeout meletakkan bekal bagi seluruh rangkaian GDSII tapeout. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem floorplanning menentukan ukuran die dan rencana daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian GDSII tapeout. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok GDSII tapeout tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam GDSII tapeout</li>
    <li>Pokok hubungan dasar GDSII tapeout pada subbab ini</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; kerangka kerja terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — GDSII tapeout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di GDSII tapeout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam GDSII tapeout. Ruang subbab sebelumnya ("Pengertian GDSII tapeout dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan GDSII tapeout pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian GDSII tapeout dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan GDSII tapeout pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada GDSII tapeout rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam GDSII tapeout. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan GDSII tapeout pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian GDSII tapeout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai GDSII tapeout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan GDSII tapeout pada kasus nyata dalam GDSII tapeout</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; kerangka kerja terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — GDSII tapeout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di GDSII tapeout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem analisis waktu statis memeriksa setup dan hold semua jalur pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam GDSII tapeout. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar GDSII tapeout") dan subbab berikutnya ("Batas keabsahan dan kegagalan model GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada GDSII tapeout rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam GDSII tapeout. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem floorplanning menentukan ukuran die dan rencana daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian GDSII tapeout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai GDSII tapeout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam GDSII tapeout</li>
    <li>Pokok kegagalan model GDSII tapeout pada subbab ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah GDSII tapeout, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — GDSII tapeout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam GDSII tapeout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks GDSII tapeout.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada GDSII tapeout, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang GDSII tapeout yang memuat GDSII tapeout: diketahui dan ditanyakan ditulis lebih dulu, pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras diterapkan pada GDSII tapeout baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada GDSII tapeout diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada GDSII tapeout, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini GDSII tapeout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan GDSII tapeout pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan GDSII tapeout pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem sintesis mengubah RTL menjadi netlist tingkat gerbang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian GDSII tapeout. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil GDSII tapeout dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang GDSII tapeout dalam GDSII tapeout</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; dimensi hitung terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah GDSII tapeout, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (GDSII tapeout) diurai lebih dulu, sebab kekeliruan pada GDSII tapeout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks GDSII tapeout.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada GDSII tapeout, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang GDSII tapeout yang memuat GDSII tapeout: diketahui dan ditanyakan ditulis lebih dulu, pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon diterapkan pada GDSII tapeout baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada GDSII tapeout diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada GDSII tapeout, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini GDSII tapeout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal GDSII tapeout untuk dipakai pada bab berikutnya, "Studi kasus: floorplanning pada sistem nyata". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Studi kasus: floorplanning pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian floorplanning dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar floorplanning; Bukti, data, dan contoh pendukung floorplanning; Penerapan floorplanning pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: floorplanning pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian floorplanning dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian studi kasus: floorplanning pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil floorplanning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian floorplanning dalam studi kasus: floorplanning pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; dimensi hitung terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti floorplanning sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Istilah penyusunnya — floorplanning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: floorplanning pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur floorplanning diringkas oleh pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi floorplanning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus floorplanning dari awal sampai akhir: rumusan soal, penerapan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang pada floorplanning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data floorplanning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang floorplanning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: floorplanning pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, floorplanning meletakkan bekal bagi seluruh rangkaian studi kasus: floorplanning pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil floorplanning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian studi kasus: floorplanning pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan floorplanning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: floorplanning pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: floorplanning pada sistem nyata</li>
    <li>Pokok hubungan dasar floorplanning pada subbab ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah floorplanning, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Unsur istilah yang menyusunnya (floorplanning) diurai lebih dulu, sebab kekeliruan pada studi kasus: floorplanning pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks floorplanning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada floorplanning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: floorplanning pada sistem nyata yang memuat floorplanning: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis waktu statis memeriksa setup dan hold semua jalur diterapkan pada floorplanning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada floorplanning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada floorplanning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: floorplanning pada sistem nyata. Ruang subbab sebelumnya ("Pengertian floorplanning dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian floorplanning dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada floorplanning ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sintesis mengubah RTL menjadi netlist tingkat gerbang); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian studi kasus: floorplanning pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil floorplanning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: floorplanning pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung floorplanning pada subbab ini</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: floorplanning dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — floorplanning menentukan ukuran die dan rencana daya. Unsur istilah yang menyusunnya (floorplanning) diurai lebih dulu, sebab kekeliruan pada studi kasus: floorplanning pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada floorplanning bertumpu pada pakem kelompok ini: analisis waktu statis memeriksa setup dan hold semua jalur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal floorplanning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: floorplanning pada sistem nyata diambil kasus yang memuat floorplanning, lalu floorplanning dikerjakan mengikuti pakem sintesis mengubah RTL menjadi netlist tingkat gerbang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data floorplanning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga floorplanning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: floorplanning pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar floorplanning") dan subbab berikutnya ("Penerapan floorplanning pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar floorplanning" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan floorplanning pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan studi kasus: floorplanning pada sistem nyata dengan pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan floorplanning pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian studi kasus: floorplanning pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok floorplanning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan floorplanning pada kasus nyata dalam studi kasus: floorplanning pada sistem nyata</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: floorplanning dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — floorplanning menentukan ukuran die dan rencana daya. Unsur istilah yang menyusunnya (floorplanning) diurai lebih dulu, sebab kekeliruan pada studi kasus: floorplanning pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada floorplanning bertumpu pada pakem kelompok ini: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal floorplanning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: floorplanning pada sistem nyata diambil kasus yang memuat floorplanning, lalu floorplanning dikerjakan mengikuti pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data floorplanning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga floorplanning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: floorplanning pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung floorplanning") dan subbab berikutnya ("Batas keabsahan dan kegagalan model floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung floorplanning" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan studi kasus: floorplanning pada sistem nyata dengan pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada floorplanning, kekeliruan khas pembaca adalah tertukar antara floorplanning dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian studi kasus: floorplanning pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok floorplanning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: floorplanning pada sistem nyata</li>
    <li>Pokok kegagalan model floorplanning pada subbab ini</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; dimensi hitung terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: floorplanning dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — floorplanning menentukan ukuran die dan rencana daya. Istilah penyusunnya — floorplanning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: floorplanning pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada floorplanning bertumpu pada pakem kelompok ini: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal floorplanning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: floorplanning pada sistem nyata diambil kasus yang memuat floorplanning, lalu floorplanning dikerjakan mengikuti pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data floorplanning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga floorplanning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: floorplanning pada sistem nyata. Ruang subbab sebelumnya ("Penerapan floorplanning pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan floorplanning pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan studi kasus: floorplanning pada sistem nyata dengan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian studi kasus: floorplanning pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai floorplanning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai floorplanning dalam studi kasus: floorplanning pada sistem nyata</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah floorplanning, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Pembaca dikenalkan pada kosakata pokoknya — floorplanning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: floorplanning pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks floorplanning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada floorplanning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: floorplanning pada sistem nyata yang memuat floorplanning: diketahui dan ditanyakan ditulis lebih dulu, pakem sintesis mengubah RTL menjadi netlist tingkat gerbang diterapkan pada floorplanning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada floorplanning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada floorplanning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: floorplanning pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model floorplanning") dan subbab berikutnya ("Pertanyaan terbuka terkait floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model floorplanning" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada floorplanning ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (DRC dan LVS adalah gerbang sign-off sebelum tape-out); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Pertanyaan terbuka terkait floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian studi kasus: floorplanning pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil floorplanning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait floorplanning dalam studi kasus: floorplanning pada sistem nyata</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: floorplanning dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — floorplanning menentukan ukuran die dan rencana daya. Unsur istilah yang menyusunnya (floorplanning) diurai lebih dulu, sebab kekeliruan pada studi kasus: floorplanning pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada floorplanning bertumpu pada pakem kelompok ini: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal floorplanning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: floorplanning pada sistem nyata diambil kasus yang memuat floorplanning, lalu floorplanning dikerjakan mengikuti pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data floorplanning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga floorplanning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: floorplanning pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai floorplanning" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: floorplanning pada sistem nyata untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang floorplanning". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan studi kasus: floorplanning pada sistem nyata dengan pakem analisis waktu statis memeriksa setup dan hold semua jalur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Salah tafsir yang lazim tentang floorplanning</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui mekanisme floorplanning langkah demi langkah; Bukti, data, dan contoh pendukung floorplanning; Salah tafsir yang lazim mengenai floorplanning; Pertanyaan terbuka terkait floorplanning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang floorplanning sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme floorplanning langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian salah tafsir yang lazim tentang floorplanning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai floorplanning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme floorplanning langkah demi langkah dalam salah tafsir yang lazim tentang floorplanning</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; dimensi hitung terkait: floorplanning menentukan ukuran die dan rencana daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah floorplanning, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Unsur istilah yang menyusunnya (floorplanning) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang floorplanning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks floorplanning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada floorplanning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang floorplanning yang memuat floorplanning: diketahui dan ditanyakan ditulis lebih dulu, pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out diterapkan pada floorplanning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada floorplanning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada floorplanning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang floorplanning. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, floorplanning meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang floorplanning. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada floorplanning ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian salah tafsir yang lazim tentang floorplanning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai floorplanning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang floorplanning</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung floorplanning pada subbab ini</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: floorplanning dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — floorplanning menentukan ukuran die dan rencana daya. Pembaca dikenalkan pada kosakata pokoknya — floorplanning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang floorplanning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada floorplanning bertumpu pada pakem kelompok ini: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal floorplanning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang floorplanning diambil kasus yang memuat floorplanning, lalu floorplanning dikerjakan mengikuti pakem analisis waktu statis memeriksa setup dan hold semua jalur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data floorplanning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga floorplanning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang floorplanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme floorplanning langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme floorplanning langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang floorplanning dengan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian salah tafsir yang lazim tentang floorplanning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai floorplanning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai floorplanning dalam salah tafsir yang lazim tentang floorplanning</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; dimensi hitung terkait: floorplanning menentukan ukuran die dan rencana daya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: floorplanning dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — floorplanning menentukan ukuran die dan rencana daya. Unsur istilah yang menyusunnya (floorplanning) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang floorplanning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada floorplanning bertumpu pada pakem kelompok ini: analisis waktu statis memeriksa setup dan hold semua jalur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal floorplanning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang floorplanning diambil kasus yang memuat floorplanning, lalu floorplanning dikerjakan mengikuti pakem sintesis mengubah RTL menjadi netlist tingkat gerbang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data floorplanning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga floorplanning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang floorplanning. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung floorplanning") dan subbab berikutnya ("Pertanyaan terbuka terkait floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung floorplanning" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang floorplanning dengan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada floorplanning, kekeliruan khas pembaca adalah tertukar antara floorplanning dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian salah tafsir yang lazim tentang floorplanning. Pada akhir subbab, pembaca sanggup membedakan floorplanning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang floorplanning.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait floorplanning dalam salah tafsir yang lazim tentang floorplanning</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dimensi hitung terkait: floorplanning menentukan ukuran die dan rencana daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti floorplanning sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Unsur istilah yang menyusunnya (floorplanning) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang floorplanning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur floorplanning diringkas oleh pakem kelompok berikut: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi floorplanning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus floorplanning dari awal sampai akhir: rumusan soal, penerapan pakem analisis waktu statis memeriksa setup dan hold semua jalur pada floorplanning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data floorplanning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang floorplanning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang floorplanning. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai floorplanning") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai floorplanning" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil floorplanning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian salah tafsir yang lazim tentang floorplanning. Pada akhir subbab, pembaca sanggup membedakan floorplanning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang floorplanning.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam floorplanning dalam salah tafsir yang lazim tentang floorplanning</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti floorplanning sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Unsur istilah yang menyusunnya (floorplanning) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang floorplanning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur floorplanning diringkas oleh pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi floorplanning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus floorplanning dari awal sampai akhir: rumusan soal, penerapan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras pada floorplanning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data floorplanning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang floorplanning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang floorplanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait floorplanning") dan subbab berikutnya ("Sintesis sementara mengenai floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait floorplanning" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil floorplanning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian salah tafsir yang lazim tentang floorplanning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil floorplanning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai floorplanning dalam salah tafsir yang lazim tentang floorplanning</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; kerangka kerja terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah floorplanning, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Pembaca dikenalkan pada kosakata pokoknya — floorplanning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang floorplanning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks floorplanning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada floorplanning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang floorplanning yang memuat floorplanning: diketahui dan ditanyakan ditulis lebih dulu, pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon diterapkan pada floorplanning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada floorplanning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada floorplanning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang floorplanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam floorplanning" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang floorplanning untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami DRC/LVS". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem sintesis mengubah RTL menjadi netlist tingkat gerbang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perbandingan pendekatan dalam memahami DRC/LVS</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian DRC/LVS dan kedudukannya dalam bab ini; Mekanisme DRC/LVS langkah demi langkah; Bukti, data, dan contoh pendukung DRC/LVS; Salah tafsir yang lazim mengenai DRC/LVS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami DRC/LVS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DRC/LVS dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DRC/LVS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DRC/LVS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DRC/LVS dalam perbandingan pendekatan dalam memahami DRC/LVS</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; kerangka kerja terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DRC/LVS dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — sintesis mengubah RTL menjadi netlist tingkat gerbang. Pembaca dikenalkan pada kosakata pokoknya — DRC/LVS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami DRC/LVS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DRC/LVS bertumpu pada pakem kelompok ini: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DRC/LVS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami DRC/LVS diambil kasus yang memuat DRC/LVS, lalu DRC/LVS dikerjakan mengikuti pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DRC/LVS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DRC/LVS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami DRC/LVS. Ruang subbab berikutnya ("Mekanisme DRC/LVS langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DRC/LVS meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami DRC/LVS. Ke depan, hasilnya diteruskan ke "Mekanisme DRC/LVS langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami DRC/LVS dengan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme DRC/LVS langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DRC/LVS. Pada akhir subbab, pembaca sanggup membedakan DRC/LVS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami DRC/LVS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DRC/LVS langkah demi langkah dalam perbandingan pendekatan dalam memahami DRC/LVS</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; dimensi hitung terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DRC/LVS, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Pembaca dikenalkan pada kosakata pokoknya — DRC/LVS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami DRC/LVS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DRC/LVS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DRC/LVS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami DRC/LVS yang memuat DRC/LVS: diketahui dan ditanyakan ditulis lebih dulu, pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off diterapkan pada DRC/LVS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DRC/LVS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DRC/LVS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami DRC/LVS. Ruang subbab sebelumnya ("Pengertian DRC/LVS dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DRC/LVS dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem floorplanning menentukan ukuran die dan rencana daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DRC/LVS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DRC/LVS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DRC/LVS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami DRC/LVS</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DRC/LVS pada subbab ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; kerangka kerja terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DRC/LVS, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: sintesis mengubah RTL menjadi netlist tingkat gerbang. Istilah penyusunnya — DRC/LVS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami DRC/LVS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DRC/LVS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DRC/LVS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami DRC/LVS yang memuat DRC/LVS: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada DRC/LVS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DRC/LVS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DRC/LVS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami DRC/LVS. Ruang subbab sebelumnya ("Mekanisme DRC/LVS langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme DRC/LVS langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DRC/LVS. Pada akhir subbab, pembaca sanggup membedakan DRC/LVS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami DRC/LVS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DRC/LVS dalam perbandingan pendekatan dalam memahami DRC/LVS</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; kerangka kerja terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DRC/LVS, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Pembaca dikenalkan pada kosakata pokoknya — DRC/LVS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami DRC/LVS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DRC/LVS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DRC/LVS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami DRC/LVS yang memuat DRC/LVS: diketahui dan ditanyakan ditulis lebih dulu, pakem sintesis mengubah RTL menjadi netlist tingkat gerbang diterapkan pada DRC/LVS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DRC/LVS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DRC/LVS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami DRC/LVS. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DRC/LVS") dan subbab berikutnya ("Pertanyaan terbuka terkait DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung DRC/LVS" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem analisis waktu statis memeriksa setup dan hold semua jalur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DRC/LVS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DRC/LVS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DRC/LVS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DRC/LVS dalam perbandingan pendekatan dalam memahami DRC/LVS</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dimensi hitung terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DRC/LVS sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: sintesis mengubah RTL menjadi netlist tingkat gerbang. Istilah penyusunnya — DRC/LVS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami DRC/LVS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DRC/LVS diringkas oleh pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DRC/LVS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DRC/LVS dari awal sampai akhir: rumusan soal, penerapan pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off pada DRC/LVS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DRC/LVS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DRC/LVS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami DRC/LVS. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DRC/LVS") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai DRC/LVS" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DRC/LVS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian perbandingan pendekatan dalam memahami DRC/LVS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DRC/LVS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DRC/LVS dalam perbandingan pendekatan dalam memahami DRC/LVS</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DRC/LVS, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Pembaca dikenalkan pada kosakata pokoknya — DRC/LVS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami DRC/LVS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DRC/LVS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DRC/LVS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami DRC/LVS yang memuat DRC/LVS: diketahui dan ditanyakan ditulis lebih dulu, pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras diterapkan pada DRC/LVS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DRC/LVS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DRC/LVS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami DRC/LVS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait DRC/LVS" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami DRC/LVS untuk dipakai pada bab berikutnya, "Model teoretis untuk GDSII tapeout". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem sintesis mengubah RTL menjadi netlist tingkat gerbang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Model teoretis untuk GDSII tapeout</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui mekanisme GDSII tapeout langkah demi langkah; Bukti, data, dan contoh pendukung GDSII tapeout; Penerapan GDSII tapeout pada kasus nyata; Batas keabsahan dan kegagalan model GDSII tapeout. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk GDSII tapeout sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme GDSII tapeout langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian model teoretis untuk GDSII tapeout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai GDSII tapeout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme GDSII tapeout langkah demi langkah dalam model teoretis untuk GDSII tapeout</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; dimensi hitung terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah GDSII tapeout, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (GDSII tapeout) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk GDSII tapeout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks GDSII tapeout.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada GDSII tapeout, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk GDSII tapeout yang memuat GDSII tapeout: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada GDSII tapeout baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada GDSII tapeout diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada GDSII tapeout, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk GDSII tapeout. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, GDSII tapeout meletakkan bekal bagi seluruh rangkaian model teoretis untuk GDSII tapeout. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada GDSII tapeout ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian model teoretis untuk GDSII tapeout. Pada akhir subbab, pembaca sanggup membedakan GDSII tapeout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk GDSII tapeout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk GDSII tapeout</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung GDSII tapeout pada subbab ini</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; kerangka kerja terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — GDSII tapeout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk GDSII tapeout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem analisis waktu statis memeriksa setup dan hold semua jalur pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk GDSII tapeout. Ruang subbab sebelumnya ("Mekanisme GDSII tapeout langkah demi langkah") dan subbab berikutnya ("Penerapan GDSII tapeout pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme GDSII tapeout langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan GDSII tapeout pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan GDSII tapeout pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian model teoretis untuk GDSII tapeout. Pada akhir subbab, pembaca sanggup membedakan GDSII tapeout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk GDSII tapeout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan GDSII tapeout pada kasus nyata dalam model teoretis untuk GDSII tapeout</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah GDSII tapeout, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — GDSII tapeout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk GDSII tapeout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks GDSII tapeout.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada GDSII tapeout, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk GDSII tapeout yang memuat GDSII tapeout: diketahui dan ditanyakan ditulis lebih dulu, pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out diterapkan pada GDSII tapeout baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada GDSII tapeout diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada GDSII tapeout, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk GDSII tapeout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung GDSII tapeout") dan subbab berikutnya ("Batas keabsahan dan kegagalan model GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem floorplanning menentukan ukuran die dan rencana daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada GDSII tapeout ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (sintesis mengubah RTL menjadi netlist tingkat gerbang); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian model teoretis untuk GDSII tapeout. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok GDSII tapeout tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk GDSII tapeout</li>
    <li>Pokok kegagalan model GDSII tapeout pada subbab ini</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; kerangka kerja terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: GDSII tapeout dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — GDSII tapeout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk GDSII tapeout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada GDSII tapeout bertumpu pada pakem kelompok ini: sintesis mengubah RTL menjadi netlist tingkat gerbang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal GDSII tapeout dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk GDSII tapeout diambil kasus yang memuat GDSII tapeout, lalu GDSII tapeout dikerjakan mengikuti pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data GDSII tapeout dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga GDSII tapeout harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk GDSII tapeout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan GDSII tapeout pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan GDSII tapeout pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan model teoretis untuk GDSII tapeout dengan pakem floorplanning menentukan ukuran die dan rencana daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian model teoretis untuk GDSII tapeout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai GDSII tapeout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait GDSII tapeout dalam model teoretis untuk GDSII tapeout</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; dimensi hitung terkait: floorplanning menentukan ukuran die dan rencana daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — GDSII tapeout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk GDSII tapeout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk GDSII tapeout. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model GDSII tapeout") dan subbab berikutnya ("Sintesis sementara mengenai GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem analisis waktu statis memeriksa setup dan hold semua jalur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian model teoretis untuk GDSII tapeout. Pada akhir subbab, pembaca sanggup membedakan GDSII tapeout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk GDSII tapeout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai GDSII tapeout dalam model teoretis untuk GDSII tapeout</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; kerangka kerja terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: GDSII tapeout dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (GDSII tapeout) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk GDSII tapeout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada GDSII tapeout bertumpu pada pakem kelompok ini: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal GDSII tapeout dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk GDSII tapeout diambil kasus yang memuat GDSII tapeout, lalu GDSII tapeout dikerjakan mengikuti pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data GDSII tapeout dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga GDSII tapeout harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk GDSII tapeout. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk GDSII tapeout untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada clock tree synthesis". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan model teoretis untuk GDSII tapeout dengan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Parameter penentu dan sensitivitasnya pada clock tree synthesis</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui mekanisme clock tree synthesis langkah demi langkah; Bukti, data, dan contoh pendukung clock tree synthesis; Penerapan clock tree synthesis pada kasus nyata; Salah tafsir yang lazim mengenai clock tree synthesis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada clock tree synthesis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme clock tree synthesis langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada clock tree synthesis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok clock tree synthesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme clock tree synthesis langkah demi langkah dalam parameter penentu dan sensitivitasnya pada clock tree synthesis</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; kerangka kerja terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: clock tree synthesis dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Pembaca dikenalkan pada kosakata pokoknya — clock tree synthesis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada clock tree synthesis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada clock tree synthesis bertumpu pada pakem kelompok ini: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal clock tree synthesis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada clock tree synthesis diambil kasus yang memuat clock tree synthesis, lalu clock tree synthesis dikerjakan mengikuti pakem analisis waktu statis memeriksa setup dan hold semua jalur sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data clock tree synthesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga clock tree synthesis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada clock tree synthesis. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung clock tree synthesis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, clock tree synthesis meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada clock tree synthesis. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung clock tree synthesis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada clock tree synthesis dengan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada clock tree synthesis, kekeliruan khas pembaca adalah tertukar antara clock tree synthesis dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung clock tree synthesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada clock tree synthesis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai clock tree synthesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada clock tree synthesis</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung clock tree synthesis pada subbab ini</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah clock tree synthesis, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Pembaca dikenalkan pada kosakata pokoknya — clock tree synthesis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada clock tree synthesis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks clock tree synthesis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada clock tree synthesis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada clock tree synthesis yang memuat clock tree synthesis: diketahui dan ditanyakan ditulis lebih dulu, pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out diterapkan pada clock tree synthesis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada clock tree synthesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada clock tree synthesis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada clock tree synthesis. Ruang subbab sebelumnya ("Mekanisme clock tree synthesis langkah demi langkah") dan subbab berikutnya ("Penerapan clock tree synthesis pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme clock tree synthesis langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, clock tree synthesis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan clock tree synthesis pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan clock tree synthesis pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada clock tree synthesis. Pada akhir subbab, pembaca sanggup membedakan clock tree synthesis dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada clock tree synthesis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan clock tree synthesis pada kasus nyata dalam parameter penentu dan sensitivitasnya pada clock tree synthesis</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah clock tree synthesis, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Istilah penyusunnya — clock tree synthesis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada clock tree synthesis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks clock tree synthesis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada clock tree synthesis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada clock tree synthesis yang memuat clock tree synthesis: diketahui dan ditanyakan ditulis lebih dulu, pakem sintesis mengubah RTL menjadi netlist tingkat gerbang diterapkan pada clock tree synthesis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada clock tree synthesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada clock tree synthesis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada clock tree synthesis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung clock tree synthesis") dan subbab berikutnya ("Salah tafsir yang lazim mengenai clock tree synthesis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung clock tree synthesis" sebagai bekal masuk; tanpa bekal itu, clock tree synthesis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai clock tree synthesis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem floorplanning menentukan ukuran die dan rencana daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada clock tree synthesis ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai clock tree synthesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada clock tree synthesis. Pada akhir subbab, pembaca sanggup membedakan clock tree synthesis dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada clock tree synthesis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai clock tree synthesis dalam parameter penentu dan sensitivitasnya pada clock tree synthesis</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; kerangka kerja terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: clock tree synthesis dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — sintesis mengubah RTL menjadi netlist tingkat gerbang. Istilah penyusunnya — clock tree synthesis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada clock tree synthesis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada clock tree synthesis bertumpu pada pakem kelompok ini: analisis waktu statis memeriksa setup dan hold semua jalur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal clock tree synthesis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada clock tree synthesis diambil kasus yang memuat clock tree synthesis, lalu clock tree synthesis dikerjakan mengikuti pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data clock tree synthesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga clock tree synthesis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada clock tree synthesis. Ruang subbab sebelumnya ("Penerapan clock tree synthesis pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan clock tree synthesis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan clock tree synthesis pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, clock tree synthesis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan clock tree synthesis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada clock tree synthesis dengan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada clock tree synthesis, kekeliruan khas pembaca adalah tertukar antara clock tree synthesis dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan clock tree synthesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada clock tree synthesis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai clock tree synthesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan clock tree synthesis dalam parameter penentu dan sensitivitasnya pada clock tree synthesis</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti clock tree synthesis sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — clock tree synthesis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada clock tree synthesis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur clock tree synthesis diringkas oleh pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi clock tree synthesis pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus clock tree synthesis dari awal sampai akhir: rumusan soal, penerapan pakem floorplanning menentukan ukuran die dan rencana daya pada clock tree synthesis, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data clock tree synthesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang clock tree synthesis dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada clock tree synthesis. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai clock tree synthesis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai clock tree synthesis" sebagai bekal masuk; tanpa bekal itu, clock tree synthesis kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada clock tree synthesis untuk dipakai pada bab berikutnya, "Studi kasus: placement pada sistem nyata". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil clock tree synthesis sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada clock tree synthesis rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada clock tree synthesis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Studi kasus: placement pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian placement dan kedudukannya dalam bab ini; Mekanisme placement langkah demi langkah; Salah tafsir yang lazim mengenai placement; Pertanyaan terbuka terkait placement. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: placement pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian placement dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian studi kasus: placement pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil placement dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian placement dalam studi kasus: placement pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah placement, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — placement — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: placement pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks placement.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada placement, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: placement pada sistem nyata yang memuat placement: diketahui dan ditanyakan ditulis lebih dulu, pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras diterapkan pada placement baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada placement diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada placement, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: placement pada sistem nyata. Ruang subbab berikutnya ("Mekanisme placement langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, placement meletakkan bekal bagi seluruh rangkaian studi kasus: placement pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme placement langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme placement langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian studi kasus: placement pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan placement dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: placement pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme placement langkah demi langkah dalam studi kasus: placement pada sistem nyata</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti placement sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (placement) diurai lebih dulu, sebab kekeliruan pada studi kasus: placement pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur placement diringkas oleh pakem kelompok berikut: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi placement pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus placement dari awal sampai akhir: rumusan soal, penerapan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon pada placement, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data placement yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang placement dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: placement pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian placement dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian placement dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai placement", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil placement sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada placement rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: placement pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian studi kasus: placement pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan placement dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: placement pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai placement dalam studi kasus: placement pada sistem nyata</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti placement sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Istilah penyusunnya — placement — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: placement pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur placement diringkas oleh pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi placement pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus placement dari awal sampai akhir: rumusan soal, penerapan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang pada placement, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data placement yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang placement dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: placement pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme placement langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme placement langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait placement", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil placement sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada placement rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: placement pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem floorplanning menentukan ukuran die dan rencana daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian studi kasus: placement pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan placement dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: placement pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait placement dalam studi kasus: placement pada sistem nyata</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti placement sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Istilah penyusunnya — placement — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: placement pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur placement diringkas oleh pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi placement pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus placement dari awal sampai akhir: rumusan soal, penerapan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon pada placement, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data placement yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang placement dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: placement pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai placement") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai placement" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan placement", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil placement sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian studi kasus: placement pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil placement dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan placement dalam studi kasus: placement pada sistem nyata</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah placement, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Istilah penyusunnya — placement — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: placement pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks placement.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada placement, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: placement pada sistem nyata yang memuat placement: diketahui dan ditanyakan ditulis lebih dulu, pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out diterapkan pada placement baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada placement diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada placement, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: placement pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait placement" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: placement pada sistem nyata untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang DRC/LVS". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem floorplanning menentukan ukuran die dan rencana daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada placement ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (analisis waktu statis memeriksa setup dan hold semua jalur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang DRC/LVS</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian DRC/LVS dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar DRC/LVS; Mekanisme DRC/LVS langkah demi langkah; Bukti, data, dan contoh pendukung DRC/LVS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang DRC/LVS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DRC/LVS dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian batas keabsahan uraian tentang DRC/LVS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DRC/LVS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DRC/LVS dalam batas keabsahan uraian tentang DRC/LVS</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DRC/LVS sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Istilah penyusunnya — DRC/LVS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang DRC/LVS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DRC/LVS diringkas oleh pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DRC/LVS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DRC/LVS dari awal sampai akhir: rumusan soal, penerapan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon pada DRC/LVS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DRC/LVS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DRC/LVS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang DRC/LVS. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DRC/LVS meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang DRC/LVS. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DRC/LVS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian batas keabsahan uraian tentang DRC/LVS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DRC/LVS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang DRC/LVS</li>
    <li>Pokok hubungan dasar DRC/LVS pada subbab ini</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DRC/LVS sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: sintesis mengubah RTL menjadi netlist tingkat gerbang. Unsur istilah yang menyusunnya (DRC/LVS) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang DRC/LVS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DRC/LVS diringkas oleh pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DRC/LVS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DRC/LVS dari awal sampai akhir: rumusan soal, penerapan pakem analisis waktu statis memeriksa setup dan hold semua jalur pada DRC/LVS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DRC/LVS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DRC/LVS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang DRC/LVS. Ruang subbab sebelumnya ("Pengertian DRC/LVS dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme DRC/LVS langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DRC/LVS dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme DRC/LVS langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem floorplanning menentukan ukuran die dan rencana daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DRC/LVS sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DRC/LVS rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang DRC/LVS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme DRC/LVS langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian batas keabsahan uraian tentang DRC/LVS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DRC/LVS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DRC/LVS langkah demi langkah dalam batas keabsahan uraian tentang DRC/LVS</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; dimensi hitung terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DRC/LVS dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — sintesis mengubah RTL menjadi netlist tingkat gerbang. Pembaca dikenalkan pada kosakata pokoknya — DRC/LVS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang DRC/LVS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DRC/LVS bertumpu pada pakem kelompok ini: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DRC/LVS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang DRC/LVS diambil kasus yang memuat DRC/LVS, lalu DRC/LVS dikerjakan mengikuti pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DRC/LVS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DRC/LVS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang DRC/LVS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DRC/LVS") dan subbab berikutnya ("Bukti, data, dan contoh pendukung DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar DRC/LVS" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang DRC/LVS dengan pakem analisis waktu statis memeriksa setup dan hold semua jalur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DRC/LVS, kekeliruan khas pembaca adalah tertukar antara DRC/LVS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian batas keabsahan uraian tentang DRC/LVS. Pada akhir subbab, pembaca sanggup membedakan DRC/LVS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang DRC/LVS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang DRC/LVS</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DRC/LVS pada subbab ini</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DRC/LVS sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Pembaca dikenalkan pada kosakata pokoknya — DRC/LVS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang DRC/LVS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DRC/LVS diringkas oleh pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DRC/LVS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DRC/LVS dari awal sampai akhir: rumusan soal, penerapan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang pada DRC/LVS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DRC/LVS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DRC/LVS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang DRC/LVS. Ruang subbab sebelumnya ("Mekanisme DRC/LVS langkah demi langkah") dan subbab berikutnya ("Penerapan DRC/LVS pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme DRC/LVS langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan DRC/LVS pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem floorplanning menentukan ukuran die dan rencana daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DRC/LVS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan DRC/LVS pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian batas keabsahan uraian tentang DRC/LVS. Pada akhir subbab, pembaca sanggup membedakan DRC/LVS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang DRC/LVS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DRC/LVS pada kasus nyata dalam batas keabsahan uraian tentang DRC/LVS</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DRC/LVS sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Istilah penyusunnya — DRC/LVS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang DRC/LVS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DRC/LVS diringkas oleh pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DRC/LVS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DRC/LVS dari awal sampai akhir: rumusan soal, penerapan pakem analisis waktu statis memeriksa setup dan hold semua jalur pada DRC/LVS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DRC/LVS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DRC/LVS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang DRC/LVS. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DRC/LVS") dan subbab berikutnya ("Pertanyaan terbuka terkait DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung DRC/LVS" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DRC/LVS sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DRC/LVS rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang DRC/LVS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian batas keabsahan uraian tentang DRC/LVS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DRC/LVS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DRC/LVS dalam batas keabsahan uraian tentang DRC/LVS</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DRC/LVS, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Istilah penyusunnya — DRC/LVS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang DRC/LVS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DRC/LVS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DRC/LVS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang DRC/LVS yang memuat DRC/LVS: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada DRC/LVS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DRC/LVS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DRC/LVS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang DRC/LVS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan DRC/LVS pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan DRC/LVS pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang DRC/LVS untuk dipakai pada bab berikutnya, "Bukti dan data mengenai GDSII tapeout". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem sintesis mengubah RTL menjadi netlist tingkat gerbang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Bukti dan data mengenai GDSII tapeout</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui bukti, data, dan contoh pendukung GDSII tapeout; Penerapan GDSII tapeout pada kasus nyata; Salah tafsir yang lazim mengenai GDSII tapeout; Pertanyaan terbuka terkait GDSII tapeout. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai GDSII tapeout sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian bukti dan data mengenai GDSII tapeout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai GDSII tapeout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai GDSII tapeout</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung GDSII tapeout pada subbab ini</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dimensi hitung terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: GDSII tapeout dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — GDSII tapeout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai GDSII tapeout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada GDSII tapeout bertumpu pada pakem kelompok ini: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal GDSII tapeout dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai GDSII tapeout diambil kasus yang memuat GDSII tapeout, lalu GDSII tapeout dikerjakan mengikuti pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data GDSII tapeout dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga GDSII tapeout harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai GDSII tapeout. Ruang subbab berikutnya ("Penerapan GDSII tapeout pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, GDSII tapeout meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai GDSII tapeout. Ke depan, hasilnya diteruskan ke "Penerapan GDSII tapeout pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai GDSII tapeout dengan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan GDSII tapeout pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian bukti dan data mengenai GDSII tapeout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai GDSII tapeout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan GDSII tapeout pada kasus nyata dalam bukti dan data mengenai GDSII tapeout</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; kerangka kerja terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (GDSII tapeout) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai GDSII tapeout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem floorplanning menentukan ukuran die dan rencana daya pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai GDSII tapeout. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung GDSII tapeout") dan subbab berikutnya ("Salah tafsir yang lazim mengenai GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada GDSII tapeout rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai GDSII tapeout. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian bukti dan data mengenai GDSII tapeout. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok GDSII tapeout tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai GDSII tapeout dalam bukti dan data mengenai GDSII tapeout</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah GDSII tapeout, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — GDSII tapeout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai GDSII tapeout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks GDSII tapeout.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada GDSII tapeout, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai GDSII tapeout yang memuat GDSII tapeout: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada GDSII tapeout baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada GDSII tapeout diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada GDSII tapeout, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai GDSII tapeout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan GDSII tapeout pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan GDSII tapeout pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada GDSII tapeout ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian bukti dan data mengenai GDSII tapeout. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil GDSII tapeout dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait GDSII tapeout dalam bukti dan data mengenai GDSII tapeout</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — GDSII tapeout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai GDSII tapeout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem floorplanning menentukan ukuran die dan rencana daya pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai GDSII tapeout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai GDSII tapeout") dan subbab berikutnya ("Sintesis sementara mengenai GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem analisis waktu statis memeriksa setup dan hold semua jalur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian bukti dan data mengenai GDSII tapeout. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok GDSII tapeout tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai GDSII tapeout dalam bukti dan data mengenai GDSII tapeout</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — GDSII tapeout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai GDSII tapeout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai GDSII tapeout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai GDSII tapeout untuk dipakai pada bab berikutnya, "Keterkaitan clock tree synthesis dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Keterkaitan clock tree synthesis dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian clock tree synthesis dan kedudukannya dalam bab ini; Mekanisme clock tree synthesis langkah demi langkah; Penerapan clock tree synthesis pada kasus nyata; Pertanyaan terbuka terkait clock tree synthesis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan clock tree synthesis dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian clock tree synthesis dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian keterkaitan clock tree synthesis dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok clock tree synthesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian clock tree synthesis dalam keterkaitan clock tree synthesis dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah clock tree synthesis, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Pembaca dikenalkan pada kosakata pokoknya — clock tree synthesis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan clock tree synthesis dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks clock tree synthesis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada clock tree synthesis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan clock tree synthesis dengan bahasan lain di buku ini yang memuat clock tree synthesis: diketahui dan ditanyakan ditulis lebih dulu, pakem sintesis mengubah RTL menjadi netlist tingkat gerbang diterapkan pada clock tree synthesis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada clock tree synthesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada clock tree synthesis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan clock tree synthesis dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Mekanisme clock tree synthesis langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, clock tree synthesis meletakkan bekal bagi seluruh rangkaian keterkaitan clock tree synthesis dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme clock tree synthesis langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme clock tree synthesis langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian keterkaitan clock tree synthesis dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai clock tree synthesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme clock tree synthesis langkah demi langkah dalam keterkaitan clock tree synthesis dengan bahasan lain di buku ini</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; dimensi hitung terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti clock tree synthesis sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — clock tree synthesis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan clock tree synthesis dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur clock tree synthesis diringkas oleh pakem kelompok berikut: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi clock tree synthesis pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus clock tree synthesis dari awal sampai akhir: rumusan soal, penerapan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out pada clock tree synthesis, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data clock tree synthesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang clock tree synthesis dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan clock tree synthesis dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian clock tree synthesis dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan clock tree synthesis pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian clock tree synthesis dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, clock tree synthesis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan clock tree synthesis pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem floorplanning menentukan ukuran die dan rencana daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil clock tree synthesis sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada clock tree synthesis rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan clock tree synthesis dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan clock tree synthesis pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian keterkaitan clock tree synthesis dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil clock tree synthesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan clock tree synthesis pada kasus nyata dalam keterkaitan clock tree synthesis dengan bahasan lain di buku ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; dimensi hitung terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: clock tree synthesis dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — sintesis mengubah RTL menjadi netlist tingkat gerbang. Pembaca dikenalkan pada kosakata pokoknya — clock tree synthesis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan clock tree synthesis dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada clock tree synthesis bertumpu pada pakem kelompok ini: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal clock tree synthesis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan clock tree synthesis dengan bahasan lain di buku ini diambil kasus yang memuat clock tree synthesis, lalu clock tree synthesis dikerjakan mengikuti pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data clock tree synthesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga clock tree synthesis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan clock tree synthesis dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme clock tree synthesis langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait clock tree synthesis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme clock tree synthesis langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, clock tree synthesis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait clock tree synthesis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan keterkaitan clock tree synthesis dengan bahasan lain di buku ini dengan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada clock tree synthesis, kekeliruan khas pembaca adalah tertukar antara clock tree synthesis dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait clock tree synthesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian keterkaitan clock tree synthesis dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan clock tree synthesis dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan clock tree synthesis dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait clock tree synthesis dalam keterkaitan clock tree synthesis dengan bahasan lain di buku ini</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah clock tree synthesis, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: sintesis mengubah RTL menjadi netlist tingkat gerbang. Unsur istilah yang menyusunnya (clock tree synthesis) diurai lebih dulu, sebab kekeliruan pada keterkaitan clock tree synthesis dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks clock tree synthesis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada clock tree synthesis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan clock tree synthesis dengan bahasan lain di buku ini yang memuat clock tree synthesis: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada clock tree synthesis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada clock tree synthesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada clock tree synthesis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan clock tree synthesis dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan clock tree synthesis pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam clock tree synthesis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan clock tree synthesis pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, clock tree synthesis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam clock tree synthesis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam clock tree synthesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian keterkaitan clock tree synthesis dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil clock tree synthesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam clock tree synthesis dalam keterkaitan clock tree synthesis dengan bahasan lain di buku ini</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; kerangka kerja terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah clock tree synthesis, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Istilah penyusunnya — clock tree synthesis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan clock tree synthesis dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks clock tree synthesis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada clock tree synthesis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan clock tree synthesis dengan bahasan lain di buku ini yang memuat clock tree synthesis: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada clock tree synthesis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada clock tree synthesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada clock tree synthesis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan clock tree synthesis dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait clock tree synthesis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait clock tree synthesis" sebagai bekal masuk; tanpa bekal itu, clock tree synthesis kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan clock tree synthesis dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Pendalaman: DRC/LVS". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem sintesis mengubah RTL menjadi netlist tingkat gerbang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendalaman: DRC/LVS</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian DRC/LVS dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar DRC/LVS; Mekanisme DRC/LVS langkah demi langkah; Penerapan DRC/LVS pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: DRC/LVS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DRC/LVS dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian pendalaman: DRC/LVS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DRC/LVS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DRC/LVS dalam pendalaman: DRC/LVS</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DRC/LVS sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (DRC/LVS) diurai lebih dulu, sebab kekeliruan pada pendalaman: DRC/LVS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DRC/LVS diringkas oleh pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DRC/LVS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DRC/LVS dari awal sampai akhir: rumusan soal, penerapan pakem analisis waktu statis memeriksa setup dan hold semua jalur pada DRC/LVS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DRC/LVS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DRC/LVS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: DRC/LVS. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DRC/LVS meletakkan bekal bagi seluruh rangkaian pendalaman: DRC/LVS. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DRC/LVS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian pendalaman: DRC/LVS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DRC/LVS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: DRC/LVS</li>
    <li>Pokok hubungan dasar DRC/LVS pada subbab ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; dimensi hitung terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DRC/LVS, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Unsur istilah yang menyusunnya (DRC/LVS) diurai lebih dulu, sebab kekeliruan pada pendalaman: DRC/LVS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DRC/LVS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DRC/LVS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: DRC/LVS yang memuat DRC/LVS: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis waktu statis memeriksa setup dan hold semua jalur diterapkan pada DRC/LVS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DRC/LVS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DRC/LVS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: DRC/LVS. Ruang subbab sebelumnya ("Pengertian DRC/LVS dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme DRC/LVS langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DRC/LVS dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme DRC/LVS langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DRC/LVS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme DRC/LVS langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian pendalaman: DRC/LVS. Pada akhir subbab, pembaca sanggup membedakan DRC/LVS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: DRC/LVS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DRC/LVS langkah demi langkah dalam pendalaman: DRC/LVS</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; kerangka kerja terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DRC/LVS dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — sintesis mengubah RTL menjadi netlist tingkat gerbang. Unsur istilah yang menyusunnya (DRC/LVS) diurai lebih dulu, sebab kekeliruan pada pendalaman: DRC/LVS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DRC/LVS bertumpu pada pakem kelompok ini: floorplanning menentukan ukuran die dan rencana daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DRC/LVS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: DRC/LVS diambil kasus yang memuat DRC/LVS, lalu DRC/LVS dikerjakan mengikuti pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DRC/LVS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DRC/LVS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: DRC/LVS. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DRC/LVS") dan subbab berikutnya ("Penerapan DRC/LVS pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar DRC/LVS" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan DRC/LVS pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: DRC/LVS dengan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DRC/LVS, kekeliruan khas pembaca adalah tertukar antara DRC/LVS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan DRC/LVS pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian pendalaman: DRC/LVS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DRC/LVS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DRC/LVS pada kasus nyata dalam pendalaman: DRC/LVS</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dimensi hitung terkait: floorplanning menentukan ukuran die dan rencana daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DRC/LVS, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Istilah penyusunnya — DRC/LVS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: DRC/LVS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DRC/LVS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DRC/LVS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: DRC/LVS yang memuat DRC/LVS: diketahui dan ditanyakan ditulis lebih dulu, pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras diterapkan pada DRC/LVS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DRC/LVS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DRC/LVS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: DRC/LVS. Ruang subbab sebelumnya ("Mekanisme DRC/LVS langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme DRC/LVS langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem analisis waktu statis memeriksa setup dan hold semua jalur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DRC/LVS ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (DRC dan LVS adalah gerbang sign-off sebelum tape-out); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian pendalaman: DRC/LVS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DRC/LVS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DRC/LVS dalam pendalaman: DRC/LVS</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DRC/LVS, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — DRC/LVS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: DRC/LVS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DRC/LVS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DRC/LVS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: DRC/LVS yang memuat DRC/LVS: diketahui dan ditanyakan ditulis lebih dulu, pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon diterapkan pada DRC/LVS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DRC/LVS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DRC/LVS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: DRC/LVS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan DRC/LVS pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan DRC/LVS pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian pendalaman: DRC/LVS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DRC/LVS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan DRC/LVS dalam pendalaman: DRC/LVS</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DRC/LVS dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — analisis waktu statis memeriksa setup dan hold semua jalur. Pembaca dikenalkan pada kosakata pokoknya — DRC/LVS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: DRC/LVS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DRC/LVS bertumpu pada pakem kelompok ini: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DRC/LVS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: DRC/LVS diambil kasus yang memuat DRC/LVS, lalu DRC/LVS dikerjakan mengikuti pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DRC/LVS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DRC/LVS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: DRC/LVS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DRC/LVS") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang DRC/LVS" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: DRC/LVS dengan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DRC/LVS, kekeliruan khas pembaca adalah tertukar antara DRC/LVS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian pendalaman: DRC/LVS. Pada akhir subbab, pembaca sanggup membedakan DRC/LVS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: DRC/LVS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DRC/LVS dalam pendalaman: DRC/LVS</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dimensi hitung terkait: floorplanning menentukan ukuran die dan rencana daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DRC/LVS, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — DRC/LVS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: DRC/LVS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DRC/LVS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DRC/LVS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: DRC/LVS yang memuat DRC/LVS: diketahui dan ditanyakan ditulis lebih dulu, pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras diterapkan pada DRC/LVS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DRC/LVS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DRC/LVS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: DRC/LVS. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan DRC/LVS" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: DRC/LVS untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan routing". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Contoh penerapan gagasan routing</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian routing dan kedudukannya dalam bab ini; Mekanisme routing langkah demi langkah; Batas keabsahan dan kegagalan model routing; Sejarah singkat pemahaman tentang routing. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan routing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian routing dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan routing secara tepat dalam rangkaian contoh penerapan gagasan routing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok routing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian routing dalam contoh penerapan gagasan routing</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti routing sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Istilah penyusunnya — routing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan routing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur routing diringkas oleh pakem kelompok berikut: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi routing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus routing dari awal sampai akhir: rumusan soal, penerapan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang pada routing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data routing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang routing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan routing. Ruang subbab berikutnya ("Mekanisme routing langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, routing meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan routing. Ke depan, hasilnya diteruskan ke "Mekanisme routing langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil routing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme routing langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan routing secara tepat dalam rangkaian contoh penerapan gagasan routing. Pada akhir subbab, pembaca sanggup membedakan routing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan routing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme routing langkah demi langkah dalam contoh penerapan gagasan routing</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: routing dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — analisis waktu statis memeriksa setup dan hold semua jalur. Pembaca dikenalkan pada kosakata pokoknya — routing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan routing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada routing bertumpu pada pakem kelompok ini: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal routing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan routing diambil kasus yang memuat routing, lalu routing dikerjakan mengikuti pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data routing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga routing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan routing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian routing dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model routing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian routing dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, routing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model routing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan routing dengan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada routing, kekeliruan khas pembaca adalah tertukar antara routing dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model routing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan routing secara tepat dalam rangkaian contoh penerapan gagasan routing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil routing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan routing</li>
    <li>Pokok kegagalan model routing pada subbab ini</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah routing, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: sintesis mengubah RTL menjadi netlist tingkat gerbang. Istilah penyusunnya — routing — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan routing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks routing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada routing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan routing yang memuat routing: diketahui dan ditanyakan ditulis lebih dulu, pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out diterapkan pada routing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada routing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada routing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan routing. Ruang subbab sebelumnya ("Mekanisme routing langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang routing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme routing langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, routing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang routing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem floorplanning menentukan ukuran die dan rencana daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang routing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan routing secara tepat dalam rangkaian contoh penerapan gagasan routing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil routing dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang routing dalam contoh penerapan gagasan routing</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti routing sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Unsur istilah yang menyusunnya (routing) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan routing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur routing diringkas oleh pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi routing pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus routing dari awal sampai akhir: rumusan soal, penerapan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras pada routing, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data routing yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang routing dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan routing. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model routing") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan routing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model routing" sebagai bekal masuk; tanpa bekal itu, routing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan routing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil routing sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan routing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan routing secara tepat dalam rangkaian contoh penerapan gagasan routing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok routing tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan routing dalam contoh penerapan gagasan routing</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah routing, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Pembaca dikenalkan pada kosakata pokoknya — routing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan routing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks routing.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada routing, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan routing yang memuat routing: diketahui dan ditanyakan ditulis lebih dulu, pakem sintesis mengubah RTL menjadi netlist tingkat gerbang diterapkan pada routing baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada routing diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada routing, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan routing. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang routing") dan subbab berikutnya ("Sintesis sementara mengenai routing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang routing" sebagai bekal masuk; tanpa bekal itu, routing kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai routing", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada routing ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai routing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan routing secara tepat dalam rangkaian contoh penerapan gagasan routing. Pada akhir subbab, pembaca sanggup membedakan routing dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan routing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai routing dalam contoh penerapan gagasan routing</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; kerangka kerja terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: routing dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Pembaca dikenalkan pada kosakata pokoknya — routing — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan routing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada routing bertumpu pada pakem kelompok ini: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal routing dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan routing diambil kasus yang memuat routing, lalu routing dikerjakan mengikuti pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data routing dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga routing harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan routing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan routing") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan routing" sebagai bekal masuk; tanpa bekal itu, routing kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan routing untuk dipakai pada bab berikutnya, "Bukti dan data mengenai signoff flow". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan routing dengan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Bukti dan data mengenai signoff flow</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian signoff flow dan kedudukannya dalam bab ini; Penerapan signoff flow pada kasus nyata; Pertanyaan terbuka terkait signoff flow; Sejarah singkat pemahaman tentang signoff flow. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai signoff flow sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian signoff flow dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signoff flow secara tepat dalam rangkaian bukti dan data mengenai signoff flow. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil signoff flow dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian signoff flow dalam bukti dan data mengenai signoff flow</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti signoff flow sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Pembaca dikenalkan pada kosakata pokoknya — signoff flow — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai signoff flow, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur signoff flow diringkas oleh pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi signoff flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus signoff flow dari awal sampai akhir: rumusan soal, penerapan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out pada signoff flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data signoff flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang signoff flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai signoff flow. Ruang subbab berikutnya ("Penerapan signoff flow pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, signoff flow meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai signoff flow. Ke depan, hasilnya diteruskan ke "Penerapan signoff flow pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem floorplanning menentukan ukuran die dan rencana daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil signoff flow sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan signoff flow pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signoff flow secara tepat dalam rangkaian bukti dan data mengenai signoff flow. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil signoff flow dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan signoff flow pada kasus nyata dalam bukti dan data mengenai signoff flow</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: signoff flow dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Istilah penyusunnya — signoff flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai signoff flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada signoff flow bertumpu pada pakem kelompok ini: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal signoff flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai signoff flow diambil kasus yang memuat signoff flow, lalu signoff flow dikerjakan mengikuti pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data signoff flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga signoff flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai signoff flow. Ruang subbab sebelumnya ("Pengertian signoff flow dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait signoff flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian signoff flow dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, signoff flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait signoff flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai signoff flow dengan pakem analisis waktu statis memeriksa setup dan hold semua jalur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada signoff flow, kekeliruan khas pembaca adalah tertukar antara signoff flow dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait signoff flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signoff flow secara tepat dalam rangkaian bukti dan data mengenai signoff flow. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok signoff flow tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait signoff flow dalam bukti dan data mengenai signoff flow</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: signoff flow dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — DRC dan LVS adalah gerbang sign-off sebelum tape-out. Istilah penyusunnya — signoff flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai signoff flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada signoff flow bertumpu pada pakem kelompok ini: analisis waktu statis memeriksa setup dan hold semua jalur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal signoff flow dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai signoff flow diambil kasus yang memuat signoff flow, lalu signoff flow dikerjakan mengikuti pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data signoff flow dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga signoff flow harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai signoff flow dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan signoff flow pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang signoff flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan signoff flow pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, signoff flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang signoff flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai signoff flow dengan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang signoff flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signoff flow secara tepat dalam rangkaian bukti dan data mengenai signoff flow. Pada akhir subbab, pembaca sanggup membedakan signoff flow dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai signoff flow.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang signoff flow dalam bukti dan data mengenai signoff flow</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah signoff flow, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Pembaca dikenalkan pada kosakata pokoknya — signoff flow — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai signoff flow, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks signoff flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada signoff flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai signoff flow yang memuat signoff flow: diketahui dan ditanyakan ditulis lebih dulu, pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off diterapkan pada signoff flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada signoff flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada signoff flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai signoff flow. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait signoff flow") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan signoff flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait signoff flow" sebagai bekal masuk; tanpa bekal itu, signoff flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan signoff flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan signoff flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signoff flow secara tepat dalam rangkaian bukti dan data mengenai signoff flow. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai signoff flow — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan signoff flow dalam bukti dan data mengenai signoff flow</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dimensi hitung terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti signoff flow sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Pembaca dikenalkan pada kosakata pokoknya — signoff flow — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai signoff flow, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur signoff flow diringkas oleh pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi signoff flow pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus signoff flow dari awal sampai akhir: rumusan soal, penerapan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras pada signoff flow, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data signoff flow yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang signoff flow dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai signoff flow. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang signoff flow") dan subbab berikutnya ("Sintesis sementara mengenai signoff flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang signoff flow" sebagai bekal masuk; tanpa bekal itu, signoff flow kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai signoff flow", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem analisis waktu statis memeriksa setup dan hold semua jalur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil signoff flow sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada signoff flow rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai signoff flow. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem floorplanning menentukan ukuran die dan rencana daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai signoff flow</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan signoff flow secara tepat dalam rangkaian bukti dan data mengenai signoff flow. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai signoff flow — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai signoff flow dalam bukti dan data mengenai signoff flow</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; kerangka kerja terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah signoff flow, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Istilah penyusunnya — signoff flow — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai signoff flow. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks signoff flow.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada signoff flow, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai signoff flow yang memuat signoff flow: diketahui dan ditanyakan ditulis lebih dulu, pakem sintesis mengubah RTL menjadi netlist tingkat gerbang diterapkan pada signoff flow baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada signoff flow diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada signoff flow, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai signoff flow dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan signoff flow") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan signoff flow" sebagai bekal masuk; tanpa bekal itu, signoff flow kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai signoff flow untuk dipakai pada bab berikutnya, "DRC/LVS". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: DRC/LVS</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian DRC/LVS dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar DRC/LVS; Mekanisme DRC/LVS langkah demi langkah; Bukti, data, dan contoh pendukung DRC/LVS. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan DRC/LVS sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DRC/LVS dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian DRC/LVS. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DRC/LVS tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DRC/LVS dalam DRC/LVS</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; kerangka kerja terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DRC/LVS, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (DRC/LVS) diurai lebih dulu, sebab kekeliruan pada DRC/LVS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DRC/LVS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DRC/LVS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang DRC/LVS yang memuat DRC/LVS: diketahui dan ditanyakan ditulis lebih dulu, pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out diterapkan pada DRC/LVS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DRC/LVS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DRC/LVS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam DRC/LVS. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DRC/LVS meletakkan bekal bagi seluruh rangkaian DRC/LVS. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian DRC/LVS. Pada akhir subbab, pembaca sanggup membedakan DRC/LVS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam DRC/LVS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam DRC/LVS</li>
    <li>Pokok hubungan dasar DRC/LVS pada subbab ini</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dimensi hitung terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DRC/LVS sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: sintesis mengubah RTL menjadi netlist tingkat gerbang. Unsur istilah yang menyusunnya (DRC/LVS) diurai lebih dulu, sebab kekeliruan pada DRC/LVS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DRC/LVS diringkas oleh pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DRC/LVS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DRC/LVS dari awal sampai akhir: rumusan soal, penerapan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon pada DRC/LVS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DRC/LVS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DRC/LVS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam DRC/LVS. Ruang subbab sebelumnya ("Pengertian DRC/LVS dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme DRC/LVS langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DRC/LVS dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme DRC/LVS langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DRC/LVS sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DRC/LVS rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam DRC/LVS. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme DRC/LVS langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian DRC/LVS. Pada akhir subbab, pembaca sanggup membedakan DRC/LVS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam DRC/LVS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DRC/LVS langkah demi langkah dalam DRC/LVS</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DRC/LVS dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — floorplanning menentukan ukuran die dan rencana daya. Istilah penyusunnya — DRC/LVS — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam DRC/LVS. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DRC/LVS bertumpu pada pakem kelompok ini: analisis waktu statis memeriksa setup dan hold semua jalur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DRC/LVS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi DRC/LVS diambil kasus yang memuat DRC/LVS, lalu DRC/LVS dikerjakan mengikuti pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DRC/LVS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DRC/LVS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam DRC/LVS. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DRC/LVS") dan subbab berikutnya ("Bukti, data, dan contoh pendukung DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar DRC/LVS" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan DRC/LVS dengan pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DRC/LVS, kekeliruan khas pembaca adalah tertukar antara DRC/LVS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian DRC/LVS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DRC/LVS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam DRC/LVS</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DRC/LVS pada subbab ini</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DRC/LVS dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — DRC/LVS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di DRC/LVS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DRC/LVS bertumpu pada pakem kelompok ini: analisis waktu statis memeriksa setup dan hold semua jalur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DRC/LVS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi DRC/LVS diambil kasus yang memuat DRC/LVS, lalu DRC/LVS dikerjakan mengikuti pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DRC/LVS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DRC/LVS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam DRC/LVS. Ruang subbab sebelumnya ("Mekanisme DRC/LVS langkah demi langkah") dan subbab berikutnya ("Penerapan DRC/LVS pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme DRC/LVS langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan DRC/LVS pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan DRC/LVS dengan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan DRC/LVS pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian DRC/LVS. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DRC/LVS — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DRC/LVS pada kasus nyata dalam DRC/LVS</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; kerangka kerja terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DRC/LVS dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Pembaca dikenalkan pada kosakata pokoknya — DRC/LVS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di DRC/LVS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DRC/LVS bertumpu pada pakem kelompok ini: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DRC/LVS dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi DRC/LVS diambil kasus yang memuat DRC/LVS, lalu DRC/LVS dikerjakan mengikuti pakem sintesis mengubah RTL menjadi netlist tingkat gerbang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DRC/LVS dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DRC/LVS harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini DRC/LVS dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DRC/LVS") dan subbab berikutnya ("Pertanyaan terbuka terkait DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung DRC/LVS" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan DRC/LVS dengan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DRC/LVS, kekeliruan khas pembaca adalah tertukar antara DRC/LVS dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian DRC/LVS. Pada akhir subbab, pembaca sanggup membedakan DRC/LVS dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam DRC/LVS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DRC/LVS dalam DRC/LVS</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; kerangka kerja terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DRC/LVS sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: sintesis mengubah RTL menjadi netlist tingkat gerbang. Unsur istilah yang menyusunnya (DRC/LVS) diurai lebih dulu, sebab kekeliruan pada DRC/LVS umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DRC/LVS diringkas oleh pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DRC/LVS pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DRC/LVS dari awal sampai akhir: rumusan soal, penerapan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon pada DRC/LVS, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DRC/LVS yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DRC/LVS dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam DRC/LVS. Ruang subbab sebelumnya ("Penerapan DRC/LVS pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan DRC/LVS pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai DRC/LVS", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem analisis waktu statis memeriksa setup dan hold semua jalur; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DRC/LVS sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai DRC/LVS</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DRC/LVS secara tepat dalam rangkaian DRC/LVS. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DRC/LVS dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai DRC/LVS dalam DRC/LVS</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dimensi hitung terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DRC/LVS, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Pembaca dikenalkan pada kosakata pokoknya — DRC/LVS — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di DRC/LVS, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DRC/LVS.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DRC/LVS, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang DRC/LVS yang memuat DRC/LVS: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis waktu statis memeriksa setup dan hold semua jalur diterapkan pada DRC/LVS baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DRC/LVS diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DRC/LVS, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam DRC/LVS. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DRC/LVS") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait DRC/LVS" sebagai bekal masuk; tanpa bekal itu, DRC/LVS kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal DRC/LVS untuk dipakai pada bab berikutnya, "Bukti dan data mengenai floorplanning". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Bukti dan data mengenai floorplanning</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian floorplanning dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar floorplanning; Pertanyaan terbuka terkait floorplanning; Sejarah singkat pemahaman tentang floorplanning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai floorplanning sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian floorplanning dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian bukti dan data mengenai floorplanning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil floorplanning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian floorplanning dalam bukti dan data mengenai floorplanning</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dimensi hitung terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah floorplanning, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Istilah penyusunnya — floorplanning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai floorplanning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks floorplanning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada floorplanning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai floorplanning yang memuat floorplanning: diketahui dan ditanyakan ditulis lebih dulu, pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras diterapkan pada floorplanning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada floorplanning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada floorplanning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai floorplanning. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, floorplanning meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai floorplanning. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian bukti dan data mengenai floorplanning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai floorplanning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai floorplanning</li>
    <li>Pokok hubungan dasar floorplanning pada subbab ini</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: floorplanning dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — floorplanning menentukan ukuran die dan rencana daya. Istilah penyusunnya — floorplanning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai floorplanning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada floorplanning bertumpu pada pakem kelompok ini: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal floorplanning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai floorplanning diambil kasus yang memuat floorplanning, lalu floorplanning dikerjakan mengikuti pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data floorplanning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga floorplanning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai floorplanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian floorplanning dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian floorplanning dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai floorplanning dengan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada floorplanning, kekeliruan khas pembaca adalah tertukar antara floorplanning dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian bukti dan data mengenai floorplanning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok floorplanning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait floorplanning dalam bukti dan data mengenai floorplanning</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti floorplanning sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Istilah penyusunnya — floorplanning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai floorplanning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur floorplanning diringkas oleh pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi floorplanning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus floorplanning dari awal sampai akhir: rumusan soal, penerapan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out pada floorplanning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data floorplanning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang floorplanning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai floorplanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar floorplanning") dan subbab berikutnya ("Sejarah singkat pemahaman tentang floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar floorplanning" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil floorplanning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian bukti dan data mengenai floorplanning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok floorplanning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang floorplanning dalam bukti dan data mengenai floorplanning</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah floorplanning, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Pembaca dikenalkan pada kosakata pokoknya — floorplanning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai floorplanning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks floorplanning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada floorplanning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai floorplanning yang memuat floorplanning: diketahui dan ditanyakan ditulis lebih dulu, pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out diterapkan pada floorplanning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada floorplanning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada floorplanning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai floorplanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait floorplanning") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait floorplanning" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian bukti dan data mengenai floorplanning. Pada akhir subbab, pembaca sanggup membedakan floorplanning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai floorplanning.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan floorplanning dalam bukti dan data mengenai floorplanning</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti floorplanning sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: floorplanning menentukan ukuran die dan rencana daya. Pembaca dikenalkan pada kosakata pokoknya — floorplanning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai floorplanning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur floorplanning diringkas oleh pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi floorplanning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus floorplanning dari awal sampai akhir: rumusan soal, penerapan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out pada floorplanning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data floorplanning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang floorplanning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai floorplanning. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang floorplanning") dan subbab berikutnya ("Sintesis sementara mengenai floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang floorplanning" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai floorplanning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil floorplanning sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada floorplanning rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai floorplanning. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai floorplanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan floorplanning secara tepat dalam rangkaian bukti dan data mengenai floorplanning. Pada akhir subbab, pembaca sanggup membedakan floorplanning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai floorplanning.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai floorplanning dalam bukti dan data mengenai floorplanning</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; kerangka kerja terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: floorplanning dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — floorplanning menentukan ukuran die dan rencana daya. Istilah penyusunnya — floorplanning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai floorplanning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada floorplanning bertumpu pada pakem kelompok ini: analisis waktu statis memeriksa setup dan hold semua jalur. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal floorplanning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai floorplanning diambil kasus yang memuat floorplanning, lalu floorplanning dikerjakan mengikuti pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data floorplanning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga floorplanning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai floorplanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan floorplanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan floorplanning" sebagai bekal masuk; tanpa bekal itu, floorplanning kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai floorplanning untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada placement". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai floorplanning dengan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Parameter penentu dan sensitivitasnya pada placement</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian placement dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung placement; Penerapan placement pada kasus nyata; Batas keabsahan dan kegagalan model placement. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada placement sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian placement dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada placement. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil placement dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian placement dalam parameter penentu dan sensitivitasnya pada placement</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dimensi hitung terkait: floorplanning menentukan ukuran die dan rencana daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti placement sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Pembaca dikenalkan pada kosakata pokoknya — placement — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur placement diringkas oleh pakem kelompok berikut: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi placement pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus placement dari awal sampai akhir: rumusan soal, penerapan pakem floorplanning menentukan ukuran die dan rencana daya pada placement, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data placement yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang placement dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada placement dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, placement meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada placement. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung placement", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil placement sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada placement. Pada akhir subbab, pembaca sanggup membedakan placement dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada placement.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada placement</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung placement pada subbab ini</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti placement sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Pembaca dikenalkan pada kosakata pokoknya — placement — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur placement diringkas oleh pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi placement pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus placement dari awal sampai akhir: rumusan soal, penerapan pakem analisis waktu statis memeriksa setup dan hold semua jalur pada placement, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data placement yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang placement dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada placement. Ruang subbab sebelumnya ("Pengertian placement dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan placement pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian placement dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan placement pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil placement sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan placement pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada placement. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai placement — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan placement pada kasus nyata dalam parameter penentu dan sensitivitasnya pada placement</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; kerangka kerja terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah placement, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Pembaca dikenalkan pada kosakata pokoknya — placement — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks placement.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada placement, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada placement yang memuat placement: diketahui dan ditanyakan ditulis lebih dulu, pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras diterapkan pada placement baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada placement diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada placement, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada placement. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung placement") dan subbab berikutnya ("Batas keabsahan dan kegagalan model placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung placement" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model placement", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada placement ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada placement. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai placement — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada placement</li>
    <li>Pokok kegagalan model placement pada subbab ini</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dimensi hitung terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah placement, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Pembaca dikenalkan pada kosakata pokoknya — placement — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DRC dan LVS adalah gerbang sign-off sebelum tape-out. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks placement.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada placement, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada placement yang memuat placement: diketahui dan ditanyakan ditulis lebih dulu, pakem analisis waktu statis memeriksa setup dan hold semua jalur diterapkan pada placement baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada placement diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada placement, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada placement. Ruang subbab sebelumnya ("Penerapan placement pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan placement pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai placement", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada placement. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok placement tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai placement dalam parameter penentu dan sensitivitasnya pada placement</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: placement dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Istilah penyusunnya — placement — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada placement. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada placement bertumpu pada pakem kelompok ini: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal placement dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada placement diambil kasus yang memuat placement, lalu placement dikerjakan mengikuti pakem sintesis mengubah RTL menjadi netlist tingkat gerbang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data placement dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga placement harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada placement. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model placement") dan subbab berikutnya ("Sejarah singkat pemahaman tentang placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model placement" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang placement", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada placement dengan pakem analisis waktu statis memeriksa setup dan hold semua jalur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada placement, kekeliruan khas pembaca adalah tertukar antara placement dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada placement. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai placement — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang placement dalam parameter penentu dan sensitivitasnya pada placement</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; kerangka kerja terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah placement, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras. Pembaca dikenalkan pada kosakata pokoknya — placement — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks placement.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada placement, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada placement yang memuat placement: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada placement baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada placement diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada placement, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada placement. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai placement") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai placement" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam placement", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem sintesis mengubah RTL menjadi netlist tingkat gerbang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam placement</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan placement secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada placement. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil placement dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam placement dalam parameter penentu dan sensitivitasnya pada placement</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dimensi hitung terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti placement sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Pembaca dikenalkan pada kosakata pokoknya — placement — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada placement, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur placement diringkas oleh pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi placement pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus placement dari awal sampai akhir: rumusan soal, penerapan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras pada placement, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data placement yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang placement dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada placement. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang placement") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang placement" sebagai bekal masuk; tanpa bekal itu, placement kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada placement untuk dipakai pada bab berikutnya, "Teknik analisis terkait GDSII tapeout". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem floorplanning menentukan ukuran die dan rencana daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil placement sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Teknik analisis terkait GDSII tapeout</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian GDSII tapeout dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung GDSII tapeout; Batas keabsahan dan kegagalan model GDSII tapeout; Sejarah singkat pemahaman tentang GDSII tapeout. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait GDSII tapeout sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian GDSII tapeout dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian teknik analisis terkait GDSII tapeout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai GDSII tapeout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian GDSII tapeout dalam teknik analisis terkait GDSII tapeout</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Pembaca dikenalkan pada kosakata pokoknya — GDSII tapeout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait GDSII tapeout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait GDSII tapeout. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, GDSII tapeout meletakkan bekal bagi seluruh rangkaian teknik analisis terkait GDSII tapeout. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem floorplanning menentukan ukuran die dan rencana daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian teknik analisis terkait GDSII tapeout. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok GDSII tapeout tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait GDSII tapeout</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung GDSII tapeout pada subbab ini</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — GDSII tapeout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait GDSII tapeout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait GDSII tapeout. Ruang subbab sebelumnya ("Pengertian GDSII tapeout dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian GDSII tapeout dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian teknik analisis terkait GDSII tapeout. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil GDSII tapeout dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait GDSII tapeout</li>
    <li>Pokok kegagalan model GDSII tapeout pada subbab ini</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; kerangka kerja terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah GDSII tapeout, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — GDSII tapeout — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait GDSII tapeout, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks GDSII tapeout.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada GDSII tapeout, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait GDSII tapeout yang memuat GDSII tapeout: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada GDSII tapeout baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada GDSII tapeout diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada GDSII tapeout, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait GDSII tapeout dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung GDSII tapeout") dan subbab berikutnya ("Sejarah singkat pemahaman tentang GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian teknik analisis terkait GDSII tapeout. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai GDSII tapeout — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang GDSII tapeout dalam teknik analisis terkait GDSII tapeout</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Unsur istilah yang menyusunnya (GDSII tapeout) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait GDSII tapeout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem floorplanning menentukan ukuran die dan rencana daya pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait GDSII tapeout. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model GDSII tapeout") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian teknik analisis terkait GDSII tapeout. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok GDSII tapeout tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan GDSII tapeout dalam teknik analisis terkait GDSII tapeout</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah GDSII tapeout, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (GDSII tapeout) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait GDSII tapeout umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks GDSII tapeout.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada GDSII tapeout, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait GDSII tapeout yang memuat GDSII tapeout: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada GDSII tapeout baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada GDSII tapeout diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada GDSII tapeout, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait GDSII tapeout. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang GDSII tapeout") dan subbab berikutnya ("Sintesis sementara mengenai GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai GDSII tapeout", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada GDSII tapeout ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (analisis waktu statis memeriksa setup dan hold semua jalur); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai GDSII tapeout</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan GDSII tapeout secara tepat dalam rangkaian teknik analisis terkait GDSII tapeout. Pada akhir subbab, pembaca sanggup membedakan GDSII tapeout dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait GDSII tapeout.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai GDSII tapeout dalam teknik analisis terkait GDSII tapeout</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dimensi hitung terkait: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti GDSII tapeout sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — GDSII tapeout — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait GDSII tapeout. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur GDSII tapeout diringkas oleh pakem kelompok berikut: analisis waktu statis memeriksa setup dan hold semua jalur. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi GDSII tapeout pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus GDSII tapeout dari awal sampai akhir: rumusan soal, penerapan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras pada GDSII tapeout, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data GDSII tapeout yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang GDSII tapeout dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait GDSII tapeout. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan GDSII tapeout") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan GDSII tapeout" sebagai bekal masuk; tanpa bekal itu, GDSII tapeout kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait GDSII tapeout untuk dipakai pada bab berikutnya, "Teknik analisis terkait clock tree synthesis". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem floorplanning menentukan ukuran die dan rencana daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil GDSII tapeout sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Teknik analisis terkait clock tree synthesis</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui pengertian clock tree synthesis dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar clock tree synthesis; Mekanisme clock tree synthesis langkah demi langkah; Teknik pengukuran yang terkait dengan clock tree synthesis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait clock tree synthesis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian clock tree synthesis dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian teknik analisis terkait clock tree synthesis. Pada akhir subbab, pembaca sanggup membedakan clock tree synthesis dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait clock tree synthesis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian clock tree synthesis dalam teknik analisis terkait clock tree synthesis</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: clock tree synthesis dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — analisis waktu statis memeriksa setup dan hold semua jalur. Istilah penyusunnya — clock tree synthesis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait clock tree synthesis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada clock tree synthesis bertumpu pada pakem kelompok ini: floorplanning menentukan ukuran die dan rencana daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal clock tree synthesis dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait clock tree synthesis diambil kasus yang memuat clock tree synthesis, lalu clock tree synthesis dikerjakan mengikuti pakem sintesis mengubah RTL menjadi netlist tingkat gerbang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data clock tree synthesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga clock tree synthesis harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait clock tree synthesis dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar clock tree synthesis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, clock tree synthesis meletakkan bekal bagi seluruh rangkaian teknik analisis terkait clock tree synthesis. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar clock tree synthesis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan teknik analisis terkait clock tree synthesis dengan pakem DRC dan LVS adalah gerbang sign-off sebelum tape-out; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar clock tree synthesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian teknik analisis terkait clock tree synthesis. Pada akhir subbab, pembaca sanggup membedakan clock tree synthesis dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait clock tree synthesis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait clock tree synthesis</li>
    <li>Pokok hubungan dasar clock tree synthesis pada subbab ini</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dimensi hitung terkait: sintesis mengubah RTL menjadi netlist tingkat gerbang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti clock tree synthesis sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Istilah penyusunnya — clock tree synthesis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait clock tree synthesis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur clock tree synthesis diringkas oleh pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi clock tree synthesis pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus clock tree synthesis dari awal sampai akhir: rumusan soal, penerapan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras pada clock tree synthesis, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data clock tree synthesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang clock tree synthesis dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait clock tree synthesis. Ruang subbab sebelumnya ("Pengertian clock tree synthesis dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme clock tree synthesis langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian clock tree synthesis dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, clock tree synthesis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme clock tree synthesis langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil clock tree synthesis sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada clock tree synthesis rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait clock tree synthesis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem floorplanning menentukan ukuran die dan rencana daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme clock tree synthesis langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian teknik analisis terkait clock tree synthesis. Pada akhir subbab, pembaca sanggup membedakan clock tree synthesis dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait clock tree synthesis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme clock tree synthesis langkah demi langkah dalam teknik analisis terkait clock tree synthesis</li>
    <li>Kerangka: floorplanning menentukan ukuran die dan rencana daya; kerangka kerja terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah clock tree synthesis, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Pembaca dikenalkan pada kosakata pokoknya — clock tree synthesis — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait clock tree synthesis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks clock tree synthesis.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada clock tree synthesis, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait clock tree synthesis yang memuat clock tree synthesis: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada clock tree synthesis baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada clock tree synthesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada clock tree synthesis, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait clock tree synthesis. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar clock tree synthesis") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan clock tree synthesis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar clock tree synthesis" sebagai bekal masuk; tanpa bekal itu, clock tree synthesis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan clock tree synthesis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada clock tree synthesis ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan clock tree synthesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian teknik analisis terkait clock tree synthesis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai clock tree synthesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan clock tree synthesis dalam teknik analisis terkait clock tree synthesis</li>
    <li>Kerangka: FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon; dimensi hitung terkait: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti clock tree synthesis sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Unsur istilah yang menyusunnya (clock tree synthesis) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait clock tree synthesis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur clock tree synthesis diringkas oleh pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi clock tree synthesis pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus clock tree synthesis dari awal sampai akhir: rumusan soal, penerapan pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras pada clock tree synthesis, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data clock tree synthesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang clock tree synthesis dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait clock tree synthesis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme clock tree synthesis langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam clock tree synthesis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme clock tree synthesis langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, clock tree synthesis kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam clock tree synthesis", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil clock tree synthesis sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada clock tree synthesis rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait clock tree synthesis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam clock tree synthesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan clock tree synthesis secara tepat dalam rangkaian teknik analisis terkait clock tree synthesis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai clock tree synthesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam clock tree synthesis dalam teknik analisis terkait clock tree synthesis</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; dimensi hitung terkait: floorplanning menentukan ukuran die dan rencana daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti clock tree synthesis sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: analisis waktu statis memeriksa setup dan hold semua jalur. Istilah penyusunnya — clock tree synthesis — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait clock tree synthesis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur clock tree synthesis diringkas oleh pakem kelompok berikut: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi clock tree synthesis pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus clock tree synthesis dari awal sampai akhir: rumusan soal, penerapan pakem FPGA memakai LUT yang dapat diprogram; ASIC tetap di silikon pada clock tree synthesis, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data clock tree synthesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang clock tree synthesis dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait clock tree synthesis. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan clock tree synthesis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan clock tree synthesis" sebagai bekal masuk; tanpa bekal itu, clock tree synthesis kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait clock tree synthesis untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem sintesis mengubah RTL menjadi netlist tingkat gerbang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil clock tree synthesis sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "VLSI Physical Design: Floorplanning hingga GDSII" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Desain IC Digital, VLSI, dan FPGA). Isi bab bergerak melalui penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: floorplanning menentukan ukuran die dan rencana daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem sintesis mengubah RTL menjadi netlist tingkat gerbang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII dengan pakem analisis waktu statis memeriksa setup dan hold semua jalur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: DRC dan LVS adalah gerbang sign-off sebelum tape-out; kerangka kerja terkait: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: floorplanning menentukan ukuran die dan rencana daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem sintesis mengubah RTL menjadi netlist tingkat gerbang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII dengan pakem analisis waktu statis memeriksa setup dan hold semua jalur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: analisis waktu statis memeriksa setup dan hold semua jalur; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: floorplanning menentukan ukuran die dan rencana daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem sintesis mengubah RTL menjadi netlist tingkat gerbang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII dengan pakem analisis waktu statis memeriksa setup dan hold semua jalur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sintesis mengubah RTL menjadi netlist tingkat gerbang; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: floorplanning menentukan ukuran die dan rencana daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem sintesis mengubah RTL menjadi netlist tingkat gerbang pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; kerangka kerja terkait: analisis waktu statis memeriksa setup dan hold semua jalur</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Desain IC Digital, VLSI, dan FPGA — alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: sintesis mengubah RTL menjadi netlist tingkat gerbang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem floorplanning menentukan ukuran die dan rencana daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII dengan pakem analisis waktu statis memeriksa setup dan hold semua jalur; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; kerangka kerja terkait: floorplanning menentukan ukuran die dan rencana daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem analisis waktu statis memeriksa setup dan hold semua jalur dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras; dimensi hitung terkait: DRC dan LVS adalah gerbang sign-off sebelum tape-out</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Desain IC Digital, VLSI, dan FPGA: alur RTL ke GDSII: spesifikasi, sintesis, verifikasi, sign-off. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: sintesis mengubah RTL menjadi netlist tingkat gerbang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem floorplanning menentukan ukuran die dan rencana daya diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: VLSI Physical Design: Floorplanning hingga GDSII dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Desain IC Digital, VLSI, dan FPGA. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem SystemVerilog dan VHDL adalah bahasa deskripsi perangkat keras dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
