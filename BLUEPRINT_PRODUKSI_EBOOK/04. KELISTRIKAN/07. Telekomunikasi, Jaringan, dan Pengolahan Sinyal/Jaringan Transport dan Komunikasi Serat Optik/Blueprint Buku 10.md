<h1>WDM dan DWDM: Multiplexing</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> WDM (Wavelength Division Multiplexing); CWDM (18 channels); DWDM (96+ channels); mux/demux; add/drop multiplexer; aplikasi di backbone. TIDAK membahas OTN (dibahas di Buku 12, rumpun Jaringan Transport dan Komunikasi Serat Optik)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; kerangka kerja terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: EDFA menguatkan banyak panjang gelombang sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing dengan pakem faktor-Q dan BER menilai kualitas tautan optik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat in-line dipasang tiap 80-100 km diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (EDFA menguatkan banyak panjang gelombang sekaligus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem faktor-Q dan BER menilai kualitas tautan optik diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: faktor-Q dan BER menilai kualitas tautan optik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem EDFA menguatkan banyak panjang gelombang sekaligus diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: penguat in-line dipasang tiap 80-100 km. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem EDFA menguatkan banyak panjang gelombang sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang mux/demux". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: WDM dan DWDM: Multiplexing dengan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Batas keabsahan uraian tentang mux/demux</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui mekanisme mux/demux langkah demi langkah; Bukti, data, dan contoh pendukung mux/demux; Penerapan mux/demux pada kasus nyata; Pertanyaan terbuka terkait mux/demux. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang mux/demux sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme mux/demux langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian batas keabsahan uraian tentang mux/demux. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mux/demux — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme mux/demux langkah demi langkah dalam batas keabsahan uraian tentang mux/demux</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mux/demux sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Pembaca dikenalkan pada kosakata pokoknya — mux/demux — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang mux/demux, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mux/demux diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mux/demux pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mux/demux dari awal sampai akhir: rumusan soal, penerapan pakem faktor-Q dan BER menilai kualitas tautan optik pada mux/demux, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mux/demux yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mux/demux dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang mux/demux. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mux/demux meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang mux/demux. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mux/demux sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mux/demux rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang mux/demux. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DWDM memuat puluhan lambda pada pita-C, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian batas keabsahan uraian tentang mux/demux. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mux/demux dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang mux/demux</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung mux/demux pada subbab ini</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mux/demux dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — penguat in-line dipasang tiap 80-100 km. Istilah penyusunnya — mux/demux — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang mux/demux. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mux/demux bertumpu pada pakem kelompok ini: EDFA menguatkan banyak panjang gelombang sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mux/demux dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang mux/demux diambil kasus yang memuat mux/demux, lalu mux/demux dikerjakan mengikuti pakem faktor-Q dan BER menilai kualitas tautan optik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mux/demux dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mux/demux harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang mux/demux. Ruang subbab sebelumnya ("Mekanisme mux/demux langkah demi langkah") dan subbab berikutnya ("Penerapan mux/demux pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme mux/demux langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan mux/demux pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang mux/demux dengan pakem DWDM memuat puluhan lambda pada pita-C; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan mux/demux pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian batas keabsahan uraian tentang mux/demux. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mux/demux dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan mux/demux pada kasus nyata dalam batas keabsahan uraian tentang mux/demux</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; kerangka kerja terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mux/demux dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — regenerasi 1R hanya menguatkan; 3R membentuk ulang. Pembaca dikenalkan pada kosakata pokoknya — mux/demux — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang mux/demux, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mux/demux bertumpu pada pakem kelompok ini: faktor-Q dan BER menilai kualitas tautan optik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mux/demux dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang mux/demux diambil kasus yang memuat mux/demux, lalu mux/demux dikerjakan mengikuti pakem EDFA menguatkan banyak panjang gelombang sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mux/demux dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mux/demux harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang mux/demux dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung mux/demux") dan subbab berikutnya ("Pertanyaan terbuka terkait mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung mux/demux" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang mux/demux dengan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mux/demux, kekeliruan khas pembaca adalah tertukar antara mux/demux dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian batas keabsahan uraian tentang mux/demux. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mux/demux — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait mux/demux dalam batas keabsahan uraian tentang mux/demux</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mux/demux sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Istilah penyusunnya — mux/demux — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang mux/demux. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mux/demux diringkas oleh pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mux/demux pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mux/demux dari awal sampai akhir: rumusan soal, penerapan pakem DWDM memuat puluhan lambda pada pita-C pada mux/demux, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mux/demux yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mux/demux dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang mux/demux. Ruang subbab sebelumnya ("Penerapan mux/demux pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan mux/demux pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mux/demux sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian batas keabsahan uraian tentang mux/demux. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mux/demux dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam mux/demux dalam batas keabsahan uraian tentang mux/demux</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mux/demux, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Pembaca dikenalkan pada kosakata pokoknya — mux/demux — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang mux/demux, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mux/demux.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mux/demux, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang mux/demux yang memuat mux/demux: diketahui dan ditanyakan ditulis lebih dulu, pakem faktor-Q dan BER menilai kualitas tautan optik diterapkan pada mux/demux baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mux/demux diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mux/demux, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang mux/demux. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait mux/demux" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang mux/demux untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi di backbone". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem penguat in-line dipasang tiap 80-100 km dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Bukti dan data mengenai aplikasi di backbone</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di backbone; Mekanisme aplikasi di backbone langkah demi langkah; Penerapan aplikasi di backbone pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di backbone. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi di backbone sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian bukti dan data mengenai aplikasi di backbone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di backbone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai aplikasi di backbone</li>
    <li>Pokok hubungan dasar aplikasi di backbone pada subbab ini</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di backbone dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — aplikasi di backbone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di backbone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di backbone bertumpu pada pakem kelompok ini: EDFA menguatkan banyak panjang gelombang sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di backbone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi di backbone diambil kasus yang memuat aplikasi di backbone, lalu aplikasi di backbone dikerjakan mengikuti pakem penguat in-line dipasang tiap 80-100 km sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di backbone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di backbone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi di backbone. Ruang subbab berikutnya ("Mekanisme aplikasi di backbone langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di backbone meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi di backbone. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di backbone langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi di backbone dengan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di backbone, kekeliruan khas pembaca adalah tertukar antara aplikasi di backbone dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di backbone langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian bukti dan data mengenai aplikasi di backbone. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di backbone tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di backbone langkah demi langkah dalam bukti dan data mengenai aplikasi di backbone</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; dimensi hitung terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di backbone, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Unsur istilah yang menyusunnya (aplikasi di backbone) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi di backbone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di backbone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di backbone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi di backbone yang memuat aplikasi di backbone: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat in-line dipasang tiap 80-100 km diterapkan pada aplikasi di backbone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di backbone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di backbone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi di backbone. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di backbone") dan subbab berikutnya ("Penerapan aplikasi di backbone pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di backbone pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem EDFA menguatkan banyak panjang gelombang sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di backbone ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (DWDM memuat puluhan lambda pada pita-C); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di backbone pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian bukti dan data mengenai aplikasi di backbone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di backbone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di backbone pada kasus nyata dalam bukti dan data mengenai aplikasi di backbone</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di backbone sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Istilah penyusunnya — aplikasi di backbone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di backbone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di backbone diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di backbone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di backbone dari awal sampai akhir: rumusan soal, penerapan pakem penguat in-line dipasang tiap 80-100 km pada aplikasi di backbone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di backbone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di backbone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di backbone. Ruang subbab sebelumnya ("Mekanisme aplikasi di backbone langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di backbone langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di backbone sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di backbone rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi di backbone. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DWDM memuat puluhan lambda pada pita-C, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian bukti dan data mengenai aplikasi di backbone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di backbone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di backbone dalam bukti dan data mengenai aplikasi di backbone</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di backbone dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Unsur istilah yang menyusunnya (aplikasi di backbone) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi di backbone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di backbone bertumpu pada pakem kelompok ini: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di backbone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi di backbone diambil kasus yang memuat aplikasi di backbone, lalu aplikasi di backbone dikerjakan mengikuti pakem DWDM memuat puluhan lambda pada pita-C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di backbone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di backbone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di backbone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di backbone pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di backbone pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi di backbone dengan pakem EDFA menguatkan banyak panjang gelombang sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di backbone, kekeliruan khas pembaca adalah tertukar antara aplikasi di backbone dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian bukti dan data mengenai aplikasi di backbone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di backbone dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi di backbone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di backbone dalam bukti dan data mengenai aplikasi di backbone</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di backbone sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Istilah penyusunnya — aplikasi di backbone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di backbone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di backbone diringkas oleh pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di backbone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di backbone dari awal sampai akhir: rumusan soal, penerapan pakem faktor-Q dan BER menilai kualitas tautan optik pada aplikasi di backbone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di backbone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di backbone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di backbone. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di backbone") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di backbone sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian bukti dan data mengenai aplikasi di backbone. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di backbone tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di backbone dalam bukti dan data mengenai aplikasi di backbone</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di backbone dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Unsur istilah yang menyusunnya (aplikasi di backbone) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi di backbone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di backbone bertumpu pada pakem kelompok ini: penguat in-line dipasang tiap 80-100 km. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di backbone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi di backbone diambil kasus yang memuat aplikasi di backbone, lalu aplikasi di backbone dikerjakan mengikuti pakem faktor-Q dan BER menilai kualitas tautan optik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di backbone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di backbone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di backbone. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi di backbone untuk dipakai pada bab berikutnya, "Mekanisme di balik mux/demux". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi di backbone dengan pakem DWDM memuat puluhan lambda pada pita-C; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Mekanisme di balik mux/demux</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui pengertian mux/demux dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar mux/demux; Mekanisme mux/demux langkah demi langkah; Salah tafsir yang lazim mengenai mux/demux. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik mux/demux sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian mux/demux dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian mekanisme di balik mux/demux. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mux/demux tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian mux/demux dalam mekanisme di balik mux/demux</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mux/demux dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — regenerasi 1R hanya menguatkan; 3R membentuk ulang. Unsur istilah yang menyusunnya (mux/demux) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik mux/demux umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mux/demux bertumpu pada pakem kelompok ini: DWDM memuat puluhan lambda pada pita-C. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mux/demux dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik mux/demux diambil kasus yang memuat mux/demux, lalu mux/demux dikerjakan mengikuti pakem EDFA menguatkan banyak panjang gelombang sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mux/demux dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mux/demux harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik mux/demux. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mux/demux meletakkan bekal bagi seluruh rangkaian mekanisme di balik mux/demux. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan mekanisme di balik mux/demux dengan pakem faktor-Q dan BER menilai kualitas tautan optik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian mekanisme di balik mux/demux. Pada akhir subbab, pembaca sanggup membedakan mux/demux dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik mux/demux.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik mux/demux</li>
    <li>Pokok hubungan dasar mux/demux pada subbab ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mux/demux sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: EDFA menguatkan banyak panjang gelombang sekaligus. Unsur istilah yang menyusunnya (mux/demux) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik mux/demux umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mux/demux diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mux/demux pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mux/demux dari awal sampai akhir: rumusan soal, penerapan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa pada mux/demux, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mux/demux yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mux/demux dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik mux/demux. Ruang subbab sebelumnya ("Pengertian mux/demux dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme mux/demux langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian mux/demux dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme mux/demux langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mux/demux sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mux/demux rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik mux/demux. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DWDM memuat puluhan lambda pada pita-C, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme mux/demux langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian mekanisme di balik mux/demux. Pada akhir subbab, pembaca sanggup membedakan mux/demux dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik mux/demux.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme mux/demux langkah demi langkah dalam mekanisme di balik mux/demux</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mux/demux sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Unsur istilah yang menyusunnya (mux/demux) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik mux/demux umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mux/demux diringkas oleh pakem kelompok berikut: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mux/demux pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mux/demux dari awal sampai akhir: rumusan soal, penerapan pakem EDFA menguatkan banyak panjang gelombang sekaligus pada mux/demux, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mux/demux yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mux/demux dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik mux/demux. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar mux/demux") dan subbab berikutnya ("Salah tafsir yang lazim mengenai mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar mux/demux" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem penguat in-line dipasang tiap 80-100 km; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mux/demux sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mux/demux rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik mux/demux. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian mekanisme di balik mux/demux. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mux/demux — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai mux/demux dalam mekanisme di balik mux/demux</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mux/demux, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Unsur istilah yang menyusunnya (mux/demux) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik mux/demux umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mux/demux.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mux/demux, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik mux/demux yang memuat mux/demux: diketahui dan ditanyakan ditulis lebih dulu, pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa diterapkan pada mux/demux baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mux/demux diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mux/demux, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik mux/demux. Ruang subbab sebelumnya ("Mekanisme mux/demux langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme mux/demux langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem EDFA menguatkan banyak panjang gelombang sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mux/demux ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (DWDM memuat puluhan lambda pada pita-C); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian mekanisme di balik mux/demux. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mux/demux dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan mux/demux dalam mekanisme di balik mux/demux</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mux/demux dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — penguat in-line dipasang tiap 80-100 km. Pembaca dikenalkan pada kosakata pokoknya — mux/demux — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik mux/demux, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mux/demux bertumpu pada pakem kelompok ini: EDFA menguatkan banyak panjang gelombang sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mux/demux dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik mux/demux diambil kasus yang memuat mux/demux, lalu mux/demux dikerjakan mengikuti pakem faktor-Q dan BER menilai kualitas tautan optik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mux/demux dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mux/demux harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik mux/demux. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai mux/demux") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai mux/demux" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan mekanisme di balik mux/demux dengan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada mux/demux, kekeliruan khas pembaca adalah tertukar antara mux/demux dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian mekanisme di balik mux/demux. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mux/demux tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam mux/demux dalam mekanisme di balik mux/demux</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mux/demux dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — regenerasi 1R hanya menguatkan; 3R membentuk ulang. Unsur istilah yang menyusunnya (mux/demux) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik mux/demux umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mux/demux bertumpu pada pakem kelompok ini: faktor-Q dan BER menilai kualitas tautan optik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mux/demux dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik mux/demux diambil kasus yang memuat mux/demux, lalu mux/demux dikerjakan mengikuti pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mux/demux dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mux/demux harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik mux/demux dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan mux/demux" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik mux/demux untuk dipakai pada bab berikutnya, "Keterkaitan add/drop multiplexer dengan bahasan lain di buku ini". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan mekanisme di balik mux/demux dengan pakem EDFA menguatkan banyak panjang gelombang sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Keterkaitan add/drop multiplexer dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui pengertian add/drop multiplexer dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar add/drop multiplexer; Mekanisme add/drop multiplexer langkah demi langkah; Batas keabsahan dan kegagalan model add/drop multiplexer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan add/drop multiplexer dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian add/drop multiplexer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan add/drop multiplexer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian add/drop multiplexer dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: add/drop multiplexer dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — EDFA menguatkan banyak panjang gelombang sekaligus. Unsur istilah yang menyusunnya (add/drop multiplexer) diurai lebih dulu, sebab kekeliruan pada keterkaitan add/drop multiplexer dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada add/drop multiplexer bertumpu pada pakem kelompok ini: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal add/drop multiplexer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan add/drop multiplexer dengan bahasan lain di buku ini diambil kasus yang memuat add/drop multiplexer, lalu add/drop multiplexer dikerjakan mengikuti pakem penguat in-line dipasang tiap 80-100 km sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data add/drop multiplexer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga add/drop multiplexer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan add/drop multiplexer dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, add/drop multiplexer meletakkan bekal bagi seluruh rangkaian keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan keterkaitan add/drop multiplexer dengan bahasan lain di buku ini dengan pakem DWDM memuat puluhan lambda pada pita-C; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai add/drop multiplexer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar add/drop multiplexer pada subbab ini</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; kerangka kerja terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: add/drop multiplexer dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — regenerasi 1R hanya menguatkan; 3R membentuk ulang. Pembaca dikenalkan pada kosakata pokoknya — add/drop multiplexer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan add/drop multiplexer dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada add/drop multiplexer bertumpu pada pakem kelompok ini: DWDM memuat puluhan lambda pada pita-C. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal add/drop multiplexer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan add/drop multiplexer dengan bahasan lain di buku ini diambil kasus yang memuat add/drop multiplexer, lalu add/drop multiplexer dikerjakan mengikuti pakem penguat in-line dipasang tiap 80-100 km sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data add/drop multiplexer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga add/drop multiplexer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian add/drop multiplexer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme add/drop multiplexer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian add/drop multiplexer dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme add/drop multiplexer langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan keterkaitan add/drop multiplexer dengan bahasan lain di buku ini dengan pakem faktor-Q dan BER menilai kualitas tautan optik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada add/drop multiplexer, kekeliruan khas pembaca adalah tertukar antara add/drop multiplexer dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme add/drop multiplexer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan add/drop multiplexer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme add/drop multiplexer langkah demi langkah dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; kerangka kerja terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah add/drop multiplexer, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Istilah penyusunnya — add/drop multiplexer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks add/drop multiplexer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada add/drop multiplexer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan add/drop multiplexer dengan bahasan lain di buku ini yang memuat add/drop multiplexer: diketahui dan ditanyakan ditulis lebih dulu, pakem EDFA menguatkan banyak panjang gelombang sekaligus diterapkan pada add/drop multiplexer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada add/drop multiplexer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada add/drop multiplexer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan add/drop multiplexer dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar add/drop multiplexer") dan subbab berikutnya ("Batas keabsahan dan kegagalan model add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem DWDM memuat puluhan lambda pada pita-C dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada add/drop multiplexer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat in-line dipasang tiap 80-100 km); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan add/drop multiplexer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model add/drop multiplexer pada subbab ini</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; kerangka kerja terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: add/drop multiplexer dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — add/drop multiplexer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada add/drop multiplexer bertumpu pada pakem kelompok ini: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal add/drop multiplexer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan add/drop multiplexer dengan bahasan lain di buku ini diambil kasus yang memuat add/drop multiplexer, lalu add/drop multiplexer dikerjakan mengikuti pakem penguat in-line dipasang tiap 80-100 km sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data add/drop multiplexer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga add/drop multiplexer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme add/drop multiplexer langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme add/drop multiplexer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan keterkaitan add/drop multiplexer dengan bahasan lain di buku ini dengan pakem EDFA menguatkan banyak panjang gelombang sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan add/drop multiplexer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai add/drop multiplexer dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti add/drop multiplexer sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Pembaca dikenalkan pada kosakata pokoknya — add/drop multiplexer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan add/drop multiplexer dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur add/drop multiplexer diringkas oleh pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi add/drop multiplexer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus add/drop multiplexer dari awal sampai akhir: rumusan soal, penerapan pakem penguat in-line dipasang tiap 80-100 km pada add/drop multiplexer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data add/drop multiplexer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang add/drop multiplexer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan add/drop multiplexer dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model add/drop multiplexer") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem EDFA menguatkan banyak panjang gelombang sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil add/drop multiplexer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada add/drop multiplexer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil add/drop multiplexer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam add/drop multiplexer dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah add/drop multiplexer, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Unsur istilah yang menyusunnya (add/drop multiplexer) diurai lebih dulu, sebab kekeliruan pada keterkaitan add/drop multiplexer dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks add/drop multiplexer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada add/drop multiplexer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan add/drop multiplexer dengan bahasan lain di buku ini yang memuat add/drop multiplexer: diketahui dan ditanyakan ditulis lebih dulu, pakem EDFA menguatkan banyak panjang gelombang sekaligus diterapkan pada add/drop multiplexer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada add/drop multiplexer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada add/drop multiplexer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan add/drop multiplexer dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan add/drop multiplexer dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan DWDM (96+ channels)". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem penguat in-line dipasang tiap 80-100 km dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Contoh penerapan gagasan DWDM (96+ channels)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui pengertian DWDM (96+ channels) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar DWDM (96+ channels); Mekanisme DWDM (96+ channels) langkah demi langkah; Batas keabsahan dan kegagalan model DWDM (96+ channels). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan DWDM (96+ channels) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DWDM (96+ channels) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DWDM (96+ channels) secara tepat dalam rangkaian contoh penerapan gagasan DWDM (96+ channels). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DWDM (96+ channels) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DWDM (96+ channels) dalam contoh penerapan gagasan DWDM (96+ channels)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DWDM (96+ channels) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — DWDM (96+ channels) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan DWDM (96+ channels). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DWDM (96+ channels) diringkas oleh pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DWDM (96+ channels) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DWDM (96+ channels) dari awal sampai akhir: rumusan soal, penerapan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang pada DWDM (96+ channels), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DWDM (96+ channels) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DWDM (96+ channels) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan DWDM (96+ channels). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar DWDM (96+ channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DWDM (96+ channels) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan DWDM (96+ channels). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar DWDM (96+ channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem EDFA menguatkan banyak panjang gelombang sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DWDM (96+ channels) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar DWDM (96+ channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DWDM (96+ channels) secara tepat dalam rangkaian contoh penerapan gagasan DWDM (96+ channels). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DWDM (96+ channels) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan DWDM (96+ channels)</li>
    <li>Pokok hubungan dasar DWDM (96+ channels) pada subbab ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DWDM (96+ channels), dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (DWDM (96+ channels)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan DWDM (96+ channels) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DWDM (96+ channels).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DWDM (96+ channels), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan DWDM (96+ channels) yang memuat DWDM (96+ channels): diketahui dan ditanyakan ditulis lebih dulu, pakem penguat in-line dipasang tiap 80-100 km diterapkan pada DWDM (96+ channels) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DWDM (96+ channels) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DWDM (96+ channels), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan DWDM (96+ channels). Ruang subbab sebelumnya ("Pengertian DWDM (96+ channels) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme DWDM (96+ channels) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DWDM (96+ channels) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DWDM (96+ channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme DWDM (96+ channels) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem faktor-Q dan BER menilai kualitas tautan optik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DWDM (96+ channels) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (EDFA menguatkan banyak panjang gelombang sekaligus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme DWDM (96+ channels) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DWDM (96+ channels) secara tepat dalam rangkaian contoh penerapan gagasan DWDM (96+ channels). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DWDM (96+ channels) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DWDM (96+ channels) langkah demi langkah dalam contoh penerapan gagasan DWDM (96+ channels)</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DWDM (96+ channels) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — DWDM (96+ channels) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan DWDM (96+ channels). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DWDM (96+ channels) bertumpu pada pakem kelompok ini: EDFA menguatkan banyak panjang gelombang sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DWDM (96+ channels) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan DWDM (96+ channels) diambil kasus yang memuat DWDM (96+ channels), lalu DWDM (96+ channels) dikerjakan mengikuti pakem penguat in-line dipasang tiap 80-100 km sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DWDM (96+ channels) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DWDM (96+ channels) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan DWDM (96+ channels) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DWDM (96+ channels)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model DWDM (96+ channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar DWDM (96+ channels)" sebagai bekal masuk; tanpa bekal itu, DWDM (96+ channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model DWDM (96+ channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan DWDM (96+ channels) dengan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DWDM (96+ channels), kekeliruan khas pembaca adalah tertukar antara DWDM (96+ channels) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model DWDM (96+ channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DWDM (96+ channels) secara tepat dalam rangkaian contoh penerapan gagasan DWDM (96+ channels). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DWDM (96+ channels) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan DWDM (96+ channels)</li>
    <li>Pokok kegagalan model DWDM (96+ channels) pada subbab ini</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DWDM (96+ channels) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (DWDM (96+ channels)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan DWDM (96+ channels) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DWDM (96+ channels) bertumpu pada pakem kelompok ini: EDFA menguatkan banyak panjang gelombang sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DWDM (96+ channels) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan DWDM (96+ channels) diambil kasus yang memuat DWDM (96+ channels), lalu DWDM (96+ channels) dikerjakan mengikuti pakem faktor-Q dan BER menilai kualitas tautan optik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DWDM (96+ channels) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DWDM (96+ channels) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan DWDM (96+ channels). Ruang subbab sebelumnya ("Mekanisme DWDM (96+ channels) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai DWDM (96+ channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme DWDM (96+ channels) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, DWDM (96+ channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai DWDM (96+ channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan DWDM (96+ channels) dengan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai DWDM (96+ channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DWDM (96+ channels) secara tepat dalam rangkaian contoh penerapan gagasan DWDM (96+ channels). Pada akhir subbab, pembaca sanggup membedakan DWDM (96+ channels) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan DWDM (96+ channels).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DWDM (96+ channels) dalam contoh penerapan gagasan DWDM (96+ channels)</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DWDM (96+ channels), dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — DWDM (96+ channels) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan DWDM (96+ channels). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: faktor-Q dan BER menilai kualitas tautan optik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DWDM (96+ channels).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DWDM (96+ channels), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan DWDM (96+ channels) yang memuat DWDM (96+ channels): diketahui dan ditanyakan ditulis lebih dulu, pakem EDFA menguatkan banyak panjang gelombang sekaligus diterapkan pada DWDM (96+ channels) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DWDM (96+ channels) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DWDM (96+ channels), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan DWDM (96+ channels) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model DWDM (96+ channels)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DWDM (96+ channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model DWDM (96+ channels)" sebagai bekal masuk; tanpa bekal itu, DWDM (96+ channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang DWDM (96+ channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DWDM (96+ channels) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (faktor-Q dan BER menilai kualitas tautan optik); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang DWDM (96+ channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DWDM (96+ channels) secara tepat dalam rangkaian contoh penerapan gagasan DWDM (96+ channels). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DWDM (96+ channels) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DWDM (96+ channels) dalam contoh penerapan gagasan DWDM (96+ channels)</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DWDM (96+ channels) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (DWDM (96+ channels)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan DWDM (96+ channels) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DWDM (96+ channels) bertumpu pada pakem kelompok ini: faktor-Q dan BER menilai kualitas tautan optik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DWDM (96+ channels) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan DWDM (96+ channels) diambil kasus yang memuat DWDM (96+ channels), lalu DWDM (96+ channels) dikerjakan mengikuti pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DWDM (96+ channels) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DWDM (96+ channels) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan DWDM (96+ channels). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DWDM (96+ channels)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan DWDM (96+ channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai DWDM (96+ channels)" sebagai bekal masuk; tanpa bekal itu, DWDM (96+ channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan DWDM (96+ channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan DWDM (96+ channels) dengan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan DWDM (96+ channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DWDM (96+ channels) secara tepat dalam rangkaian contoh penerapan gagasan DWDM (96+ channels). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DWDM (96+ channels) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan DWDM (96+ channels) dalam contoh penerapan gagasan DWDM (96+ channels)</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DWDM (96+ channels), dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Pembaca dikenalkan pada kosakata pokoknya — DWDM (96+ channels) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan DWDM (96+ channels), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DWDM (96+ channels).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DWDM (96+ channels), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan DWDM (96+ channels) yang memuat DWDM (96+ channels): diketahui dan ditanyakan ditulis lebih dulu, pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa diterapkan pada DWDM (96+ channels) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DWDM (96+ channels) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DWDM (96+ channels), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan DWDM (96+ channels) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DWDM (96+ channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang DWDM (96+ channels)" sebagai bekal masuk; tanpa bekal itu, DWDM (96+ channels) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan DWDM (96+ channels) untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang aplikasi di backbone". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DWDM (96+ channels) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat in-line dipasang tiap 80-100 km); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sejarah perkembangan pemahaman tentang aplikasi di backbone</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui pengertian aplikasi di backbone dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di backbone; Penerapan aplikasi di backbone pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di backbone. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang aplikasi di backbone sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di backbone dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di backbone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di backbone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di backbone dalam sejarah perkembangan pemahaman tentang aplikasi di backbone</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di backbone dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di backbone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi di backbone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di backbone bertumpu pada pakem kelompok ini: DWDM memuat puluhan lambda pada pita-C. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di backbone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di backbone diambil kasus yang memuat aplikasi di backbone, lalu aplikasi di backbone dikerjakan mengikuti pakem EDFA menguatkan banyak panjang gelombang sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di backbone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di backbone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi di backbone. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di backbone meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang aplikasi di backbone. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di backbone dengan pakem penguat in-line dipasang tiap 80-100 km; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di backbone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di backbone dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang aplikasi di backbone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang aplikasi di backbone</li>
    <li>Pokok hubungan dasar aplikasi di backbone pada subbab ini</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; kerangka kerja terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di backbone dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di backbone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi di backbone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di backbone bertumpu pada pakem kelompok ini: penguat in-line dipasang tiap 80-100 km. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di backbone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di backbone diambil kasus yang memuat aplikasi di backbone, lalu aplikasi di backbone dikerjakan mengikuti pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di backbone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di backbone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi di backbone. Ruang subbab sebelumnya ("Pengertian aplikasi di backbone dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi di backbone pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di backbone dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di backbone pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di backbone dengan pakem faktor-Q dan BER menilai kualitas tautan optik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di backbone, kekeliruan khas pembaca adalah tertukar antara aplikasi di backbone dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di backbone pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di backbone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di backbone dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang aplikasi di backbone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di backbone pada kasus nyata dalam sejarah perkembangan pemahaman tentang aplikasi di backbone</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di backbone sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Unsur istilah yang menyusunnya (aplikasi di backbone) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi di backbone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di backbone diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di backbone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di backbone dari awal sampai akhir: rumusan soal, penerapan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa pada aplikasi di backbone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di backbone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di backbone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi di backbone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di backbone") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem penguat in-line dipasang tiap 80-100 km; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di backbone sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di backbone rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang aplikasi di backbone. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DWDM memuat puluhan lambda pada pita-C, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di backbone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di backbone dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang aplikasi di backbone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di backbone dalam sejarah perkembangan pemahaman tentang aplikasi di backbone</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di backbone dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — faktor-Q dan BER menilai kualitas tautan optik. Istilah penyusunnya — aplikasi di backbone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di backbone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di backbone bertumpu pada pakem kelompok ini: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di backbone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di backbone diambil kasus yang memuat aplikasi di backbone, lalu aplikasi di backbone dikerjakan mengikuti pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di backbone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di backbone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi di backbone. Ruang subbab sebelumnya ("Penerapan aplikasi di backbone pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di backbone pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di backbone dengan pakem EDFA menguatkan banyak panjang gelombang sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di backbone, kekeliruan khas pembaca adalah tertukar antara aplikasi di backbone dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di backbone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di backbone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di backbone dalam sejarah perkembangan pemahaman tentang aplikasi di backbone</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di backbone, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — aplikasi di backbone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di backbone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di backbone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di backbone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang aplikasi di backbone yang memuat aplikasi di backbone: diketahui dan ditanyakan ditulis lebih dulu, pakem faktor-Q dan BER menilai kualitas tautan optik diterapkan pada aplikasi di backbone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di backbone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di backbone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi di backbone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di backbone") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem EDFA menguatkan banyak panjang gelombang sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di backbone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di backbone dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang aplikasi di backbone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di backbone dalam sejarah perkembangan pemahaman tentang aplikasi di backbone</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; kerangka kerja terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di backbone dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — faktor-Q dan BER menilai kualitas tautan optik. Unsur istilah yang menyusunnya (aplikasi di backbone) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi di backbone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di backbone bertumpu pada pakem kelompok ini: DWDM memuat puluhan lambda pada pita-C. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di backbone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di backbone diambil kasus yang memuat aplikasi di backbone, lalu aplikasi di backbone dikerjakan mengikuti pakem EDFA menguatkan banyak panjang gelombang sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di backbone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di backbone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi di backbone. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang aplikasi di backbone untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada mux/demux". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di backbone dengan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Parameter penentu dan sensitivitasnya pada mux/demux</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui pengertian mux/demux dan kedudukannya dalam bab ini; Sejarah singkat pemahaman tentang mux/demux; Teknik pengukuran yang terkait dengan mux/demux; Perbandingan dengan pendekatan lain dalam mux/demux. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada mux/demux sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian mux/demux dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada mux/demux. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mux/demux — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian mux/demux dalam parameter penentu dan sensitivitasnya pada mux/demux</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mux/demux sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Pembaca dikenalkan pada kosakata pokoknya — mux/demux — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada mux/demux, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mux/demux diringkas oleh pakem kelompok berikut: faktor-Q dan BER menilai kualitas tautan optik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mux/demux pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mux/demux dari awal sampai akhir: rumusan soal, penerapan pakem penguat in-line dipasang tiap 80-100 km pada mux/demux, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mux/demux yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mux/demux dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada mux/demux dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Sejarah singkat pemahaman tentang mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mux/demux meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada mux/demux. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem DWDM memuat puluhan lambda pada pita-C; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mux/demux sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Sejarah singkat pemahaman tentang mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada mux/demux. Pada akhir subbab, pembaca sanggup membedakan mux/demux dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada mux/demux.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang mux/demux dalam parameter penentu dan sensitivitasnya pada mux/demux</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; kerangka kerja terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mux/demux dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — penguat in-line dipasang tiap 80-100 km. Istilah penyusunnya — mux/demux — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada mux/demux. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mux/demux bertumpu pada pakem kelompok ini: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mux/demux dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada mux/demux diambil kasus yang memuat mux/demux, lalu mux/demux dikerjakan mengikuti pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mux/demux dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mux/demux harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada mux/demux dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian mux/demux dan kedudukannya dalam bab ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian mux/demux dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada mux/demux dengan pakem EDFA menguatkan banyak panjang gelombang sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada mux/demux. Pada akhir subbab, pembaca sanggup membedakan mux/demux dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada mux/demux.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan mux/demux dalam parameter penentu dan sensitivitasnya pada mux/demux</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mux/demux, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — mux/demux — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada mux/demux. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mux/demux.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mux/demux, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada mux/demux yang memuat mux/demux: diketahui dan ditanyakan ditulis lebih dulu, pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang diterapkan pada mux/demux baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mux/demux diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mux/demux, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada mux/demux. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang mux/demux") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang mux/demux" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mux/demux ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat in-line dipasang tiap 80-100 km); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada mux/demux. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mux/demux — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam mux/demux dalam parameter penentu dan sensitivitasnya pada mux/demux</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mux/demux sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Pembaca dikenalkan pada kosakata pokoknya — mux/demux — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada mux/demux, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mux/demux diringkas oleh pakem kelompok berikut: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mux/demux pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mux/demux dari awal sampai akhir: rumusan soal, penerapan pakem penguat in-line dipasang tiap 80-100 km pada mux/demux, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mux/demux yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mux/demux dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada mux/demux. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan mux/demux") dan subbab berikutnya ("Sintesis sementara mengenai mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan mux/demux" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mux/demux sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada mux/demux. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mux/demux dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai mux/demux dalam parameter penentu dan sensitivitasnya pada mux/demux</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mux/demux sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Pembaca dikenalkan pada kosakata pokoknya — mux/demux — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada mux/demux, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mux/demux diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mux/demux pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mux/demux dari awal sampai akhir: rumusan soal, penerapan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa pada mux/demux, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mux/demux yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mux/demux dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada mux/demux. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam mux/demux" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada mux/demux untuk dipakai pada bab berikutnya, "Teknik analisis terkait CWDM (18 channels)". Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem EDFA menguatkan banyak panjang gelombang sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mux/demux sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Teknik analisis terkait CWDM (18 channels)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui pengertian CWDM (18 channels) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar CWDM (18 channels); Mekanisme CWDM (18 channels) langkah demi langkah; Penerapan CWDM (18 channels) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait CWDM (18 channels) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian CWDM (18 channels) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian teknik analisis terkait CWDM (18 channels). Pada akhir subbab, pembaca sanggup membedakan CWDM (18 channels) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait CWDM (18 channels).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian CWDM (18 channels) dalam teknik analisis terkait CWDM (18 channels)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CWDM (18 channels) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — faktor-Q dan BER menilai kualitas tautan optik. Istilah penyusunnya — CWDM (18 channels) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait CWDM (18 channels). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CWDM (18 channels) bertumpu pada pakem kelompok ini: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CWDM (18 channels) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait CWDM (18 channels) diambil kasus yang memuat CWDM (18 channels), lalu CWDM (18 channels) dikerjakan mengikuti pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CWDM (18 channels) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CWDM (18 channels) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait CWDM (18 channels). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, CWDM (18 channels) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait CWDM (18 channels). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar CWDM (18 channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan teknik analisis terkait CWDM (18 channels) dengan pakem penguat in-line dipasang tiap 80-100 km; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar CWDM (18 channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian teknik analisis terkait CWDM (18 channels). Pada akhir subbab, pembaca sanggup membedakan CWDM (18 channels) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait CWDM (18 channels).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait CWDM (18 channels)</li>
    <li>Pokok hubungan dasar CWDM (18 channels) pada subbab ini</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; kerangka kerja terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CWDM (18 channels) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: EDFA menguatkan banyak panjang gelombang sekaligus. Unsur istilah yang menyusunnya (CWDM (18 channels)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait CWDM (18 channels) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CWDM (18 channels) diringkas oleh pakem kelompok berikut: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CWDM (18 channels) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CWDM (18 channels) dari awal sampai akhir: rumusan soal, penerapan pakem faktor-Q dan BER menilai kualitas tautan optik pada CWDM (18 channels), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CWDM (18 channels) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CWDM (18 channels) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait CWDM (18 channels). Ruang subbab sebelumnya ("Pengertian CWDM (18 channels) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme CWDM (18 channels) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian CWDM (18 channels) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme CWDM (18 channels) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CWDM (18 channels) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada CWDM (18 channels) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait CWDM (18 channels). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme CWDM (18 channels) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian teknik analisis terkait CWDM (18 channels). Pada akhir subbab, pembaca sanggup membedakan CWDM (18 channels) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait CWDM (18 channels).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme CWDM (18 channels) langkah demi langkah dalam teknik analisis terkait CWDM (18 channels)</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CWDM (18 channels) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — EDFA menguatkan banyak panjang gelombang sekaligus. Istilah penyusunnya — CWDM (18 channels) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait CWDM (18 channels). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CWDM (18 channels) bertumpu pada pakem kelompok ini: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CWDM (18 channels) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait CWDM (18 channels) diambil kasus yang memuat CWDM (18 channels), lalu CWDM (18 channels) dikerjakan mengikuti pakem faktor-Q dan BER menilai kualitas tautan optik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CWDM (18 channels) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CWDM (18 channels) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait CWDM (18 channels). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar CWDM (18 channels)") dan subbab berikutnya ("Penerapan CWDM (18 channels) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar CWDM (18 channels)" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan CWDM (18 channels) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan teknik analisis terkait CWDM (18 channels) dengan pakem penguat in-line dipasang tiap 80-100 km; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CWDM (18 channels), kekeliruan khas pembaca adalah tertukar antara CWDM (18 channels) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan CWDM (18 channels) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian teknik analisis terkait CWDM (18 channels). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CWDM (18 channels) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan CWDM (18 channels) pada kasus nyata dalam teknik analisis terkait CWDM (18 channels)</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CWDM (18 channels) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — faktor-Q dan BER menilai kualitas tautan optik. Pembaca dikenalkan pada kosakata pokoknya — CWDM (18 channels) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait CWDM (18 channels), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CWDM (18 channels) bertumpu pada pakem kelompok ini: DWDM memuat puluhan lambda pada pita-C. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CWDM (18 channels) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait CWDM (18 channels) diambil kasus yang memuat CWDM (18 channels), lalu CWDM (18 channels) dikerjakan mengikuti pakem penguat in-line dipasang tiap 80-100 km sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CWDM (18 channels) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CWDM (18 channels) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait CWDM (18 channels) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme CWDM (18 channels) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme CWDM (18 channels) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang CWDM (18 channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan teknik analisis terkait CWDM (18 channels) dengan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CWDM (18 channels), kekeliruan khas pembaca adalah tertukar antara CWDM (18 channels) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang CWDM (18 channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian teknik analisis terkait CWDM (18 channels). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CWDM (18 channels) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang CWDM (18 channels) dalam teknik analisis terkait CWDM (18 channels)</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CWDM (18 channels), dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: EDFA menguatkan banyak panjang gelombang sekaligus. Istilah penyusunnya — CWDM (18 channels) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait CWDM (18 channels). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CWDM (18 channels).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CWDM (18 channels), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait CWDM (18 channels) yang memuat CWDM (18 channels): diketahui dan ditanyakan ditulis lebih dulu, pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang diterapkan pada CWDM (18 channels) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CWDM (18 channels) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CWDM (18 channels), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait CWDM (18 channels) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan CWDM (18 channels) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan CWDM (18 channels) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan CWDM (18 channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan CWDM (18 channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian teknik analisis terkait CWDM (18 channels). Pada akhir subbab, pembaca sanggup membedakan CWDM (18 channels) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait CWDM (18 channels).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan CWDM (18 channels) dalam teknik analisis terkait CWDM (18 channels)</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CWDM (18 channels) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Pembaca dikenalkan pada kosakata pokoknya — CWDM (18 channels) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait CWDM (18 channels), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CWDM (18 channels) bertumpu pada pakem kelompok ini: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CWDM (18 channels) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait CWDM (18 channels) diambil kasus yang memuat CWDM (18 channels), lalu CWDM (18 channels) dikerjakan mengikuti pakem penguat in-line dipasang tiap 80-100 km sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CWDM (18 channels) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CWDM (18 channels) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait CWDM (18 channels). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang CWDM (18 channels)" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait CWDM (18 channels) untuk dipakai pada bab berikutnya, "Add/drop multiplexer". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan teknik analisis terkait CWDM (18 channels) dengan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CWDM (18 channels), kekeliruan khas pembaca adalah tertukar antara CWDM (18 channels) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Add/drop multiplexer</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui besaran penentu dan hubungan dasar add/drop multiplexer; Batas keabsahan dan kegagalan model add/drop multiplexer; Sejarah singkat pemahaman tentang add/drop multiplexer; Teknik pengukuran yang terkait dengan add/drop multiplexer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan add/drop multiplexer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian add/drop multiplexer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok add/drop multiplexer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam add/drop multiplexer</li>
    <li>Pokok hubungan dasar add/drop multiplexer pada subbab ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; kerangka kerja terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah add/drop multiplexer, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Unsur istilah yang menyusunnya (add/drop multiplexer) diurai lebih dulu, sebab kekeliruan pada add/drop multiplexer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks add/drop multiplexer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada add/drop multiplexer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang add/drop multiplexer yang memuat add/drop multiplexer: diketahui dan ditanyakan ditulis lebih dulu, pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang diterapkan pada add/drop multiplexer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada add/drop multiplexer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada add/drop multiplexer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam add/drop multiplexer. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, add/drop multiplexer meletakkan bekal bagi seluruh rangkaian add/drop multiplexer. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem penguat in-line dipasang tiap 80-100 km dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada add/drop multiplexer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (EDFA menguatkan banyak panjang gelombang sekaligus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian add/drop multiplexer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai add/drop multiplexer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam add/drop multiplexer</li>
    <li>Pokok kegagalan model add/drop multiplexer pada subbab ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah add/drop multiplexer, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Unsur istilah yang menyusunnya (add/drop multiplexer) diurai lebih dulu, sebab kekeliruan pada add/drop multiplexer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks add/drop multiplexer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada add/drop multiplexer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang add/drop multiplexer yang memuat add/drop multiplexer: diketahui dan ditanyakan ditulis lebih dulu, pakem faktor-Q dan BER menilai kualitas tautan optik diterapkan pada add/drop multiplexer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada add/drop multiplexer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada add/drop multiplexer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam add/drop multiplexer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar add/drop multiplexer") dan subbab berikutnya ("Sejarah singkat pemahaman tentang add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem EDFA menguatkan banyak panjang gelombang sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian add/drop multiplexer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai add/drop multiplexer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang add/drop multiplexer dalam add/drop multiplexer</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti add/drop multiplexer sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Unsur istilah yang menyusunnya (add/drop multiplexer) diurai lebih dulu, sebab kekeliruan pada add/drop multiplexer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur add/drop multiplexer diringkas oleh pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi add/drop multiplexer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus add/drop multiplexer dari awal sampai akhir: rumusan soal, penerapan pakem faktor-Q dan BER menilai kualitas tautan optik pada add/drop multiplexer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data add/drop multiplexer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang add/drop multiplexer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam add/drop multiplexer. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model add/drop multiplexer") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil add/drop multiplexer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian add/drop multiplexer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok add/drop multiplexer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan add/drop multiplexer dalam add/drop multiplexer</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti add/drop multiplexer sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Istilah penyusunnya — add/drop multiplexer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam add/drop multiplexer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur add/drop multiplexer diringkas oleh pakem kelompok berikut: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi add/drop multiplexer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus add/drop multiplexer dari awal sampai akhir: rumusan soal, penerapan pakem DWDM memuat puluhan lambda pada pita-C pada add/drop multiplexer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data add/drop multiplexer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang add/drop multiplexer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam add/drop multiplexer. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang add/drop multiplexer") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem penguat in-line dipasang tiap 80-100 km; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil add/drop multiplexer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada add/drop multiplexer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam add/drop multiplexer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian add/drop multiplexer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil add/drop multiplexer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam add/drop multiplexer dalam add/drop multiplexer</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah add/drop multiplexer, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: EDFA menguatkan banyak panjang gelombang sekaligus. Pembaca dikenalkan pada kosakata pokoknya — add/drop multiplexer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di add/drop multiplexer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: faktor-Q dan BER menilai kualitas tautan optik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks add/drop multiplexer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada add/drop multiplexer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang add/drop multiplexer yang memuat add/drop multiplexer: diketahui dan ditanyakan ditulis lebih dulu, pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang diterapkan pada add/drop multiplexer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada add/drop multiplexer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada add/drop multiplexer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam add/drop multiplexer. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal add/drop multiplexer untuk dipakai pada bab berikutnya, "Model teoretis untuk WDM (Wavelength Division Multiplexing)". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Model teoretis untuk WDM (Wavelength Division Multiplexing)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing); Mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah; Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing); Penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk WDM (Wavelength Division Multiplexing) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian model teoretis untuk WDM (Wavelength Division Multiplexing). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil WDM (Wavelength Division Multiplexing) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk WDM (Wavelength Division Multiplexing)</li>
    <li>Pokok hubungan dasar WDM (Wavelength Division Multiplexing) pada subbab ini</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: WDM (Wavelength Division Multiplexing) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Unsur istilah yang menyusunnya (WDM (Wavelength Division Multiplexing)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk WDM (Wavelength Division Multiplexing) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada WDM (Wavelength Division Multiplexing) bertumpu pada pakem kelompok ini: EDFA menguatkan banyak panjang gelombang sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal WDM (Wavelength Division Multiplexing) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk WDM (Wavelength Division Multiplexing) diambil kasus yang memuat WDM (Wavelength Division Multiplexing), lalu WDM (Wavelength Division Multiplexing) dikerjakan mengikuti pakem DWDM memuat puluhan lambda pada pita-C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data WDM (Wavelength Division Multiplexing) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga WDM (Wavelength Division Multiplexing) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk WDM (Wavelength Division Multiplexing). Ruang subbab berikutnya ("Mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, WDM (Wavelength Division Multiplexing) meletakkan bekal bagi seluruh rangkaian model teoretis untuk WDM (Wavelength Division Multiplexing). Ke depan, hasilnya diteruskan ke "Mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan model teoretis untuk WDM (Wavelength Division Multiplexing) dengan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada WDM (Wavelength Division Multiplexing), kekeliruan khas pembaca adalah tertukar antara WDM (Wavelength Division Multiplexing) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian model teoretis untuk WDM (Wavelength Division Multiplexing). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai WDM (Wavelength Division Multiplexing) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah dalam model teoretis untuk WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti WDM (Wavelength Division Multiplexing) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: EDFA menguatkan banyak panjang gelombang sekaligus. Pembaca dikenalkan pada kosakata pokoknya — WDM (Wavelength Division Multiplexing) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk WDM (Wavelength Division Multiplexing), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur WDM (Wavelength Division Multiplexing) diringkas oleh pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi WDM (Wavelength Division Multiplexing) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus WDM (Wavelength Division Multiplexing) dari awal sampai akhir: rumusan soal, penerapan pakem faktor-Q dan BER menilai kualitas tautan optik pada WDM (Wavelength Division Multiplexing), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data WDM (Wavelength Division Multiplexing) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang WDM (Wavelength Division Multiplexing) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil WDM (Wavelength Division Multiplexing) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada WDM (Wavelength Division Multiplexing) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk WDM (Wavelength Division Multiplexing). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penguat in-line dipasang tiap 80-100 km, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian model teoretis untuk WDM (Wavelength Division Multiplexing). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil WDM (Wavelength Division Multiplexing) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk WDM (Wavelength Division Multiplexing)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung WDM (Wavelength Division Multiplexing) pada subbab ini</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti WDM (Wavelength Division Multiplexing) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: EDFA menguatkan banyak panjang gelombang sekaligus. Unsur istilah yang menyusunnya (WDM (Wavelength Division Multiplexing)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk WDM (Wavelength Division Multiplexing) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur WDM (Wavelength Division Multiplexing) diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi WDM (Wavelength Division Multiplexing) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus WDM (Wavelength Division Multiplexing) dari awal sampai akhir: rumusan soal, penerapan pakem penguat in-line dipasang tiap 80-100 km pada WDM (Wavelength Division Multiplexing), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data WDM (Wavelength Division Multiplexing) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang WDM (Wavelength Division Multiplexing) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah") dan subbab berikutnya ("Penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil WDM (Wavelength Division Multiplexing) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian model teoretis untuk WDM (Wavelength Division Multiplexing). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok WDM (Wavelength Division Multiplexing) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata dalam model teoretis untuk WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; kerangka kerja terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti WDM (Wavelength Division Multiplexing) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Pembaca dikenalkan pada kosakata pokoknya — WDM (Wavelength Division Multiplexing) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk WDM (Wavelength Division Multiplexing), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur WDM (Wavelength Division Multiplexing) diringkas oleh pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi WDM (Wavelength Division Multiplexing) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus WDM (Wavelength Division Multiplexing) dari awal sampai akhir: rumusan soal, penerapan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa pada WDM (Wavelength Division Multiplexing), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data WDM (Wavelength Division Multiplexing) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang WDM (Wavelength Division Multiplexing) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk WDM (Wavelength Division Multiplexing) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem faktor-Q dan BER menilai kualitas tautan optik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil WDM (Wavelength Division Multiplexing) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada WDM (Wavelength Division Multiplexing) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk WDM (Wavelength Division Multiplexing). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem EDFA menguatkan banyak panjang gelombang sekaligus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian model teoretis untuk WDM (Wavelength Division Multiplexing). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai WDM (Wavelength Division Multiplexing) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing) dalam model teoretis untuk WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti WDM (Wavelength Division Multiplexing) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Unsur istilah yang menyusunnya (WDM (Wavelength Division Multiplexing)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk WDM (Wavelength Division Multiplexing) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur WDM (Wavelength Division Multiplexing) diringkas oleh pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi WDM (Wavelength Division Multiplexing) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus WDM (Wavelength Division Multiplexing) dari awal sampai akhir: rumusan soal, penerapan pakem faktor-Q dan BER menilai kualitas tautan optik pada WDM (Wavelength Division Multiplexing), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data WDM (Wavelength Division Multiplexing) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang WDM (Wavelength Division Multiplexing) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil WDM (Wavelength Division Multiplexing) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada WDM (Wavelength Division Multiplexing) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk WDM (Wavelength Division Multiplexing). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penguat in-line dipasang tiap 80-100 km, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian model teoretis untuk WDM (Wavelength Division Multiplexing). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil WDM (Wavelength Division Multiplexing) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing) dalam model teoretis untuk WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah WDM (Wavelength Division Multiplexing), dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Unsur istilah yang menyusunnya (WDM (Wavelength Division Multiplexing)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk WDM (Wavelength Division Multiplexing) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks WDM (Wavelength Division Multiplexing).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada WDM (Wavelength Division Multiplexing), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk WDM (Wavelength Division Multiplexing) yang memuat WDM (Wavelength Division Multiplexing): diketahui dan ditanyakan ditulis lebih dulu, pakem DWDM memuat puluhan lambda pada pita-C diterapkan pada WDM (Wavelength Division Multiplexing) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada WDM (Wavelength Division Multiplexing) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada WDM (Wavelength Division Multiplexing), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada WDM (Wavelength Division Multiplexing) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat in-line dipasang tiap 80-100 km); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian model teoretis untuk WDM (Wavelength Division Multiplexing). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok WDM (Wavelength Division Multiplexing) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam WDM (Wavelength Division Multiplexing) dalam model teoretis untuk WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti WDM (Wavelength Division Multiplexing) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Pembaca dikenalkan pada kosakata pokoknya — WDM (Wavelength Division Multiplexing) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk WDM (Wavelength Division Multiplexing), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur WDM (Wavelength Division Multiplexing) diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi WDM (Wavelength Division Multiplexing) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus WDM (Wavelength Division Multiplexing) dari awal sampai akhir: rumusan soal, penerapan pakem EDFA menguatkan banyak panjang gelombang sekaligus pada WDM (Wavelength Division Multiplexing), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data WDM (Wavelength Division Multiplexing) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang WDM (Wavelength Division Multiplexing) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk WDM (Wavelength Division Multiplexing) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi di backbone". Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem faktor-Q dan BER menilai kualitas tautan optik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil WDM (Wavelength Division Multiplexing) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang aplikasi di backbone</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di backbone; Bukti, data, dan contoh pendukung aplikasi di backbone; Batas keabsahan dan kegagalan model aplikasi di backbone; Salah tafsir yang lazim mengenai aplikasi di backbone. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi di backbone sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di backbone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di backbone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi di backbone</li>
    <li>Pokok hubungan dasar aplikasi di backbone pada subbab ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; kerangka kerja terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di backbone, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Istilah penyusunnya — aplikasi di backbone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di backbone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di backbone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di backbone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di backbone yang memuat aplikasi di backbone: diketahui dan ditanyakan ditulis lebih dulu, pakem EDFA menguatkan banyak panjang gelombang sekaligus diterapkan pada aplikasi di backbone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di backbone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di backbone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di backbone dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di backbone meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi di backbone. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem faktor-Q dan BER menilai kualitas tautan optik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di backbone ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat in-line dipasang tiap 80-100 km); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di backbone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di backbone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi di backbone</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di backbone pada subbab ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di backbone dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — penguat in-line dipasang tiap 80-100 km. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di backbone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di backbone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di backbone bertumpu pada pakem kelompok ini: faktor-Q dan BER menilai kualitas tautan optik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di backbone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di backbone diambil kasus yang memuat aplikasi di backbone, lalu aplikasi di backbone dikerjakan mengikuti pakem DWDM memuat puluhan lambda pada pita-C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di backbone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di backbone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di backbone. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di backbone") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di backbone dengan pakem EDFA menguatkan banyak panjang gelombang sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di backbone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di backbone dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi di backbone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi di backbone</li>
    <li>Pokok kegagalan model aplikasi di backbone pada subbab ini</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di backbone, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (aplikasi di backbone) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di backbone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di backbone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di backbone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di backbone yang memuat aplikasi di backbone: diketahui dan ditanyakan ditulis lebih dulu, pakem EDFA menguatkan banyak panjang gelombang sekaligus diterapkan pada aplikasi di backbone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di backbone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di backbone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di backbone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di backbone") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem penguat in-line dipasang tiap 80-100 km dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di backbone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di backbone dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi di backbone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di backbone dalam batas keabsahan uraian tentang aplikasi di backbone</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di backbone, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (aplikasi di backbone) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di backbone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di backbone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di backbone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di backbone yang memuat aplikasi di backbone: diketahui dan ditanyakan ditulis lebih dulu, pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang diterapkan pada aplikasi di backbone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di backbone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di backbone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di backbone. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di backbone") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem faktor-Q dan BER menilai kualitas tautan optik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di backbone ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (serat kompensasi dispersi (DCF) menekan pelebaran pulsa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di backbone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di backbone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di backbone dalam batas keabsahan uraian tentang aplikasi di backbone</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; kerangka kerja terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di backbone, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Istilah penyusunnya — aplikasi di backbone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di backbone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di backbone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di backbone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di backbone yang memuat aplikasi di backbone: diketahui dan ditanyakan ditulis lebih dulu, pakem DWDM memuat puluhan lambda pada pita-C diterapkan pada aplikasi di backbone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di backbone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di backbone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di backbone. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di backbone") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di backbone. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di backbone tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di backbone dalam batas keabsahan uraian tentang aplikasi di backbone</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di backbone, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Istilah penyusunnya — aplikasi di backbone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di backbone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di backbone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di backbone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di backbone yang memuat aplikasi di backbone: diketahui dan ditanyakan ditulis lebih dulu, pakem faktor-Q dan BER menilai kualitas tautan optik diterapkan pada aplikasi di backbone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di backbone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di backbone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di backbone. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di backbone") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem EDFA menguatkan banyak panjang gelombang sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di backbone ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (serat kompensasi dispersi (DCF) menekan pelebaran pulsa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di backbone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di backbone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di backbone dalam batas keabsahan uraian tentang aplikasi di backbone</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di backbone, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: EDFA menguatkan banyak panjang gelombang sekaligus. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di backbone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di backbone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di backbone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di backbone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di backbone yang memuat aplikasi di backbone: diketahui dan ditanyakan ditulis lebih dulu, pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa diterapkan pada aplikasi di backbone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di backbone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di backbone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di backbone. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi di backbone untuk dipakai pada bab berikutnya, "Pendalaman: add/drop multiplexer". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem faktor-Q dan BER menilai kualitas tautan optik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pendalaman: add/drop multiplexer</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui bukti, data, dan contoh pendukung add/drop multiplexer; Batas keabsahan dan kegagalan model add/drop multiplexer; Pertanyaan terbuka terkait add/drop multiplexer; Sejarah singkat pemahaman tentang add/drop multiplexer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: add/drop multiplexer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian pendalaman: add/drop multiplexer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil add/drop multiplexer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: add/drop multiplexer</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung add/drop multiplexer pada subbab ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; kerangka kerja terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: add/drop multiplexer dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Pembaca dikenalkan pada kosakata pokoknya — add/drop multiplexer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: add/drop multiplexer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada add/drop multiplexer bertumpu pada pakem kelompok ini: penguat in-line dipasang tiap 80-100 km. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal add/drop multiplexer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: add/drop multiplexer diambil kasus yang memuat add/drop multiplexer, lalu add/drop multiplexer dikerjakan mengikuti pakem EDFA menguatkan banyak panjang gelombang sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data add/drop multiplexer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga add/drop multiplexer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: add/drop multiplexer dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, add/drop multiplexer meletakkan bekal bagi seluruh rangkaian pendalaman: add/drop multiplexer. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan pendalaman: add/drop multiplexer dengan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian pendalaman: add/drop multiplexer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai add/drop multiplexer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: add/drop multiplexer</li>
    <li>Pokok kegagalan model add/drop multiplexer pada subbab ini</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah add/drop multiplexer, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Istilah penyusunnya — add/drop multiplexer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: add/drop multiplexer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: faktor-Q dan BER menilai kualitas tautan optik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks add/drop multiplexer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada add/drop multiplexer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: add/drop multiplexer yang memuat add/drop multiplexer: diketahui dan ditanyakan ditulis lebih dulu, pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa diterapkan pada add/drop multiplexer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada add/drop multiplexer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada add/drop multiplexer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: add/drop multiplexer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung add/drop multiplexer") dan subbab berikutnya ("Pertanyaan terbuka terkait add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem DWDM memuat puluhan lambda pada pita-C dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian pendalaman: add/drop multiplexer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok add/drop multiplexer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait add/drop multiplexer dalam pendalaman: add/drop multiplexer</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah add/drop multiplexer, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Istilah penyusunnya — add/drop multiplexer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: add/drop multiplexer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks add/drop multiplexer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada add/drop multiplexer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: add/drop multiplexer yang memuat add/drop multiplexer: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat in-line dipasang tiap 80-100 km diterapkan pada add/drop multiplexer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada add/drop multiplexer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada add/drop multiplexer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: add/drop multiplexer. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model add/drop multiplexer") dan subbab berikutnya ("Sejarah singkat pemahaman tentang add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem faktor-Q dan BER menilai kualitas tautan optik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian pendalaman: add/drop multiplexer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai add/drop multiplexer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang add/drop multiplexer dalam pendalaman: add/drop multiplexer</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: add/drop multiplexer dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Unsur istilah yang menyusunnya (add/drop multiplexer) diurai lebih dulu, sebab kekeliruan pada pendalaman: add/drop multiplexer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada add/drop multiplexer bertumpu pada pakem kelompok ini: DWDM memuat puluhan lambda pada pita-C. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal add/drop multiplexer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: add/drop multiplexer diambil kasus yang memuat add/drop multiplexer, lalu add/drop multiplexer dikerjakan mengikuti pakem faktor-Q dan BER menilai kualitas tautan optik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data add/drop multiplexer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga add/drop multiplexer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: add/drop multiplexer. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait add/drop multiplexer") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan pendalaman: add/drop multiplexer dengan pakem EDFA menguatkan banyak panjang gelombang sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian pendalaman: add/drop multiplexer. Pada akhir subbab, pembaca sanggup membedakan add/drop multiplexer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: add/drop multiplexer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan add/drop multiplexer dalam pendalaman: add/drop multiplexer</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti add/drop multiplexer sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: EDFA menguatkan banyak panjang gelombang sekaligus. Unsur istilah yang menyusunnya (add/drop multiplexer) diurai lebih dulu, sebab kekeliruan pada pendalaman: add/drop multiplexer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur add/drop multiplexer diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi add/drop multiplexer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus add/drop multiplexer dari awal sampai akhir: rumusan soal, penerapan pakem faktor-Q dan BER menilai kualitas tautan optik pada add/drop multiplexer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data add/drop multiplexer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang add/drop multiplexer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: add/drop multiplexer. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: add/drop multiplexer untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami CWDM (18 channels)". Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem penguat in-line dipasang tiap 80-100 km; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil add/drop multiplexer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada add/drop multiplexer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: add/drop multiplexer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DWDM memuat puluhan lambda pada pita-C, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Perbandingan pendekatan dalam memahami CWDM (18 channels)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui pengertian CWDM (18 channels) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung CWDM (18 channels); Penerapan CWDM (18 channels) pada kasus nyata; Salah tafsir yang lazim mengenai CWDM (18 channels). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami CWDM (18 channels) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian CWDM (18 channels) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami CWDM (18 channels). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CWDM (18 channels) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian CWDM (18 channels) dalam perbandingan pendekatan dalam memahami CWDM (18 channels)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CWDM (18 channels) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (CWDM (18 channels)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami CWDM (18 channels) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CWDM (18 channels) diringkas oleh pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CWDM (18 channels) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CWDM (18 channels) dari awal sampai akhir: rumusan soal, penerapan pakem penguat in-line dipasang tiap 80-100 km pada CWDM (18 channels), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CWDM (18 channels) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CWDM (18 channels) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami CWDM (18 channels). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, CWDM (18 channels) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami CWDM (18 channels). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung CWDM (18 channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem EDFA menguatkan banyak panjang gelombang sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CWDM (18 channels) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung CWDM (18 channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami CWDM (18 channels). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CWDM (18 channels) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami CWDM (18 channels)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung CWDM (18 channels) pada subbab ini</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CWDM (18 channels), dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — CWDM (18 channels) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami CWDM (18 channels). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CWDM (18 channels).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CWDM (18 channels), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami CWDM (18 channels) yang memuat CWDM (18 channels): diketahui dan ditanyakan ditulis lebih dulu, pakem penguat in-line dipasang tiap 80-100 km diterapkan pada CWDM (18 channels) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CWDM (18 channels) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CWDM (18 channels), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami CWDM (18 channels) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian CWDM (18 channels) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan CWDM (18 channels) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian CWDM (18 channels) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan CWDM (18 channels) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem faktor-Q dan BER menilai kualitas tautan optik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan CWDM (18 channels) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami CWDM (18 channels). Pada akhir subbab, pembaca sanggup membedakan CWDM (18 channels) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami CWDM (18 channels).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan CWDM (18 channels) pada kasus nyata dalam perbandingan pendekatan dalam memahami CWDM (18 channels)</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CWDM (18 channels) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — penguat in-line dipasang tiap 80-100 km. Unsur istilah yang menyusunnya (CWDM (18 channels)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami CWDM (18 channels) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CWDM (18 channels) bertumpu pada pakem kelompok ini: DWDM memuat puluhan lambda pada pita-C. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CWDM (18 channels) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami CWDM (18 channels) diambil kasus yang memuat CWDM (18 channels), lalu CWDM (18 channels) dikerjakan mengikuti pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CWDM (18 channels) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CWDM (18 channels) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami CWDM (18 channels). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung CWDM (18 channels)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung CWDM (18 channels)" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai CWDM (18 channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami CWDM (18 channels) dengan pakem faktor-Q dan BER menilai kualitas tautan optik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CWDM (18 channels), kekeliruan khas pembaca adalah tertukar antara CWDM (18 channels) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai CWDM (18 channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami CWDM (18 channels). Pada akhir subbab, pembaca sanggup membedakan CWDM (18 channels) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami CWDM (18 channels).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai CWDM (18 channels) dalam perbandingan pendekatan dalam memahami CWDM (18 channels)</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CWDM (18 channels) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Pembaca dikenalkan pada kosakata pokoknya — CWDM (18 channels) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami CWDM (18 channels), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CWDM (18 channels) diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CWDM (18 channels) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CWDM (18 channels) dari awal sampai akhir: rumusan soal, penerapan pakem faktor-Q dan BER menilai kualitas tautan optik pada CWDM (18 channels), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CWDM (18 channels) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CWDM (18 channels) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami CWDM (18 channels). Ruang subbab sebelumnya ("Penerapan CWDM (18 channels) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan CWDM (18 channels) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan CWDM (18 channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CWDM (18 channels) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada CWDM (18 channels) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami CWDM (18 channels). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DWDM memuat puluhan lambda pada pita-C, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan CWDM (18 channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami CWDM (18 channels). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CWDM (18 channels) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan CWDM (18 channels) dalam perbandingan pendekatan dalam memahami CWDM (18 channels)</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CWDM (18 channels), dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Unsur istilah yang menyusunnya (CWDM (18 channels)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami CWDM (18 channels) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CWDM (18 channels).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CWDM (18 channels), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami CWDM (18 channels) yang memuat CWDM (18 channels): diketahui dan ditanyakan ditulis lebih dulu, pakem EDFA menguatkan banyak panjang gelombang sekaligus diterapkan pada CWDM (18 channels) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CWDM (18 channels) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CWDM (18 channels), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami CWDM (18 channels). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai CWDM (18 channels)" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami CWDM (18 channels) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing)". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem DWDM memuat puluhan lambda pada pita-C dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada CWDM (18 channels) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (serat kompensasi dispersi (DCF) menekan pelebaran pulsa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui pengertian WDM (Wavelength Division Multiplexing) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing); Batas keabsahan dan kegagalan model WDM (Wavelength Division Multiplexing); Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian WDM (Wavelength Division Multiplexing) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok WDM (Wavelength Division Multiplexing) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian WDM (Wavelength Division Multiplexing) dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: WDM (Wavelength Division Multiplexing) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Pembaca dikenalkan pada kosakata pokoknya — WDM (Wavelength Division Multiplexing) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada WDM (Wavelength Division Multiplexing) bertumpu pada pakem kelompok ini: faktor-Q dan BER menilai kualitas tautan optik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal WDM (Wavelength Division Multiplexing) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing) diambil kasus yang memuat WDM (Wavelength Division Multiplexing), lalu WDM (Wavelength Division Multiplexing) dikerjakan mengikuti pakem EDFA menguatkan banyak panjang gelombang sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data WDM (Wavelength Division Multiplexing) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga WDM (Wavelength Division Multiplexing) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, WDM (Wavelength Division Multiplexing) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing) dengan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing). Pada akhir subbab, pembaca sanggup membedakan WDM (Wavelength Division Multiplexing) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing)</li>
    <li>Pokok hubungan dasar WDM (Wavelength Division Multiplexing) pada subbab ini</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti WDM (Wavelength Division Multiplexing) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (WDM (Wavelength Division Multiplexing)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur WDM (Wavelength Division Multiplexing) diringkas oleh pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi WDM (Wavelength Division Multiplexing) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus WDM (Wavelength Division Multiplexing) dari awal sampai akhir: rumusan soal, penerapan pakem faktor-Q dan BER menilai kualitas tautan optik pada WDM (Wavelength Division Multiplexing), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data WDM (Wavelength Division Multiplexing) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang WDM (Wavelength Division Multiplexing) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian WDM (Wavelength Division Multiplexing) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian WDM (Wavelength Division Multiplexing) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil WDM (Wavelength Division Multiplexing) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada WDM (Wavelength Division Multiplexing) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem EDFA menguatkan banyak panjang gelombang sekaligus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing). Pada akhir subbab, pembaca sanggup membedakan WDM (Wavelength Division Multiplexing) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing)</li>
    <li>Pokok kegagalan model WDM (Wavelength Division Multiplexing) pada subbab ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; kerangka kerja terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: WDM (Wavelength Division Multiplexing) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Pembaca dikenalkan pada kosakata pokoknya — WDM (Wavelength Division Multiplexing) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada WDM (Wavelength Division Multiplexing) bertumpu pada pakem kelompok ini: faktor-Q dan BER menilai kualitas tautan optik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal WDM (Wavelength Division Multiplexing) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing) diambil kasus yang memuat WDM (Wavelength Division Multiplexing), lalu WDM (Wavelength Division Multiplexing) dikerjakan mengikuti pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data WDM (Wavelength Division Multiplexing) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga WDM (Wavelength Division Multiplexing) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing) dengan pakem EDFA menguatkan banyak panjang gelombang sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing). Pada akhir subbab, pembaca sanggup membedakan WDM (Wavelength Division Multiplexing) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing) dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; kerangka kerja terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti WDM (Wavelength Division Multiplexing) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — WDM (Wavelength Division Multiplexing) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur WDM (Wavelength Division Multiplexing) diringkas oleh pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi WDM (Wavelength Division Multiplexing) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus WDM (Wavelength Division Multiplexing) dari awal sampai akhir: rumusan soal, penerapan pakem EDFA menguatkan banyak panjang gelombang sekaligus pada WDM (Wavelength Division Multiplexing), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data WDM (Wavelength Division Multiplexing) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang WDM (Wavelength Division Multiplexing) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model WDM (Wavelength Division Multiplexing)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil WDM (Wavelength Division Multiplexing) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada WDM (Wavelength Division Multiplexing) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penguat in-line dipasang tiap 80-100 km, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok WDM (Wavelength Division Multiplexing) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam WDM (Wavelength Division Multiplexing) dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti WDM (Wavelength Division Multiplexing) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Pembaca dikenalkan pada kosakata pokoknya — WDM (Wavelength Division Multiplexing) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur WDM (Wavelength Division Multiplexing) diringkas oleh pakem kelompok berikut: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi WDM (Wavelength Division Multiplexing) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus WDM (Wavelength Division Multiplexing) dari awal sampai akhir: rumusan soal, penerapan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa pada WDM (Wavelength Division Multiplexing), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data WDM (Wavelength Division Multiplexing) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang WDM (Wavelength Division Multiplexing) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang WDM (Wavelength Division Multiplexing) untuk dipakai pada bab berikutnya, "Keterkaitan mux/demux dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem faktor-Q dan BER menilai kualitas tautan optik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil WDM (Wavelength Division Multiplexing) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Keterkaitan mux/demux dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui pengertian mux/demux dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar mux/demux; Mekanisme mux/demux langkah demi langkah; Penerapan mux/demux pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan mux/demux dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian mux/demux dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian keterkaitan mux/demux dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mux/demux — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian mux/demux dalam keterkaitan mux/demux dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mux/demux dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (mux/demux) diurai lebih dulu, sebab kekeliruan pada keterkaitan mux/demux dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mux/demux bertumpu pada pakem kelompok ini: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mux/demux dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan mux/demux dengan bahasan lain di buku ini diambil kasus yang memuat mux/demux, lalu mux/demux dikerjakan mengikuti pakem faktor-Q dan BER menilai kualitas tautan optik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mux/demux dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mux/demux harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan mux/demux dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mux/demux meletakkan bekal bagi seluruh rangkaian keterkaitan mux/demux dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan keterkaitan mux/demux dengan bahasan lain di buku ini dengan pakem penguat in-line dipasang tiap 80-100 km; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian keterkaitan mux/demux dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mux/demux dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan mux/demux dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar mux/demux pada subbab ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mux/demux, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Pembaca dikenalkan pada kosakata pokoknya — mux/demux — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan mux/demux dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mux/demux.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mux/demux, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan mux/demux dengan bahasan lain di buku ini yang memuat mux/demux: diketahui dan ditanyakan ditulis lebih dulu, pakem DWDM memuat puluhan lambda pada pita-C diterapkan pada mux/demux baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mux/demux diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mux/demux, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan mux/demux dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian mux/demux dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme mux/demux langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian mux/demux dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme mux/demux langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem faktor-Q dan BER menilai kualitas tautan optik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mux/demux ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (EDFA menguatkan banyak panjang gelombang sekaligus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme mux/demux langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian keterkaitan mux/demux dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mux/demux tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme mux/demux langkah demi langkah dalam keterkaitan mux/demux dengan bahasan lain di buku ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; kerangka kerja terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mux/demux sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Unsur istilah yang menyusunnya (mux/demux) diurai lebih dulu, sebab kekeliruan pada keterkaitan mux/demux dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mux/demux diringkas oleh pakem kelompok berikut: faktor-Q dan BER menilai kualitas tautan optik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mux/demux pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mux/demux dari awal sampai akhir: rumusan soal, penerapan pakem DWDM memuat puluhan lambda pada pita-C pada mux/demux, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mux/demux yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mux/demux dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan mux/demux dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar mux/demux") dan subbab berikutnya ("Penerapan mux/demux pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar mux/demux" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan mux/demux pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem EDFA menguatkan banyak panjang gelombang sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mux/demux sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mux/demux rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan mux/demux dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem faktor-Q dan BER menilai kualitas tautan optik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan mux/demux pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian keterkaitan mux/demux dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan mux/demux dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan mux/demux dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan mux/demux pada kasus nyata dalam keterkaitan mux/demux dengan bahasan lain di buku ini</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mux/demux, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Unsur istilah yang menyusunnya (mux/demux) diurai lebih dulu, sebab kekeliruan pada keterkaitan mux/demux dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mux/demux.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mux/demux, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan mux/demux dengan bahasan lain di buku ini yang memuat mux/demux: diketahui dan ditanyakan ditulis lebih dulu, pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa diterapkan pada mux/demux baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mux/demux diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mux/demux, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan mux/demux dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme mux/demux langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme mux/demux langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem EDFA menguatkan banyak panjang gelombang sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mux/demux ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat in-line dipasang tiap 80-100 km); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian keterkaitan mux/demux dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mux/demux — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan mux/demux dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model mux/demux pada subbab ini</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mux/demux sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Istilah penyusunnya — mux/demux — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan mux/demux dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mux/demux diringkas oleh pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mux/demux pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mux/demux dari awal sampai akhir: rumusan soal, penerapan pakem EDFA menguatkan banyak panjang gelombang sekaligus pada mux/demux, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mux/demux yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mux/demux dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan mux/demux dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan mux/demux pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan mux/demux pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai mux/demux", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem penguat in-line dipasang tiap 80-100 km; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mux/demux sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai mux/demux</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan mux/demux secara tepat dalam rangkaian keterkaitan mux/demux dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mux/demux — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai mux/demux dalam keterkaitan mux/demux dengan bahasan lain di buku ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mux/demux, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Unsur istilah yang menyusunnya (mux/demux) diurai lebih dulu, sebab kekeliruan pada keterkaitan mux/demux dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: faktor-Q dan BER menilai kualitas tautan optik. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mux/demux.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mux/demux, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan mux/demux dengan bahasan lain di buku ini yang memuat mux/demux: diketahui dan ditanyakan ditulis lebih dulu, pakem EDFA menguatkan banyak panjang gelombang sekaligus diterapkan pada mux/demux baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mux/demux diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mux/demux, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan mux/demux dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model mux/demux") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model mux/demux" sebagai bekal masuk; tanpa bekal itu, mux/demux kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan mux/demux dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Mekanisme di balik WDM (Wavelength Division Multiplexing)". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem DWDM memuat puluhan lambda pada pita-C dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mux/demux ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (faktor-Q dan BER menilai kualitas tautan optik); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Mekanisme di balik WDM (Wavelength Division Multiplexing)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing); Mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah; Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing); Penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik WDM (Wavelength Division Multiplexing) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian mekanisme di balik WDM (Wavelength Division Multiplexing). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai WDM (Wavelength Division Multiplexing) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik WDM (Wavelength Division Multiplexing)</li>
    <li>Pokok hubungan dasar WDM (Wavelength Division Multiplexing) pada subbab ini</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: WDM (Wavelength Division Multiplexing) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — penguat in-line dipasang tiap 80-100 km. Istilah penyusunnya — WDM (Wavelength Division Multiplexing) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik WDM (Wavelength Division Multiplexing). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada WDM (Wavelength Division Multiplexing) bertumpu pada pakem kelompok ini: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal WDM (Wavelength Division Multiplexing) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik WDM (Wavelength Division Multiplexing) diambil kasus yang memuat WDM (Wavelength Division Multiplexing), lalu WDM (Wavelength Division Multiplexing) dikerjakan mengikuti pakem DWDM memuat puluhan lambda pada pita-C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data WDM (Wavelength Division Multiplexing) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga WDM (Wavelength Division Multiplexing) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik WDM (Wavelength Division Multiplexing). Ruang subbab berikutnya ("Mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, WDM (Wavelength Division Multiplexing) meletakkan bekal bagi seluruh rangkaian mekanisme di balik WDM (Wavelength Division Multiplexing). Ke depan, hasilnya diteruskan ke "Mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan mekanisme di balik WDM (Wavelength Division Multiplexing) dengan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada WDM (Wavelength Division Multiplexing), kekeliruan khas pembaca adalah tertukar antara WDM (Wavelength Division Multiplexing) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian mekanisme di balik WDM (Wavelength Division Multiplexing). Pada akhir subbab, pembaca sanggup membedakan WDM (Wavelength Division Multiplexing) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik WDM (Wavelength Division Multiplexing).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah dalam mekanisme di balik WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah WDM (Wavelength Division Multiplexing), dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Istilah penyusunnya — WDM (Wavelength Division Multiplexing) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik WDM (Wavelength Division Multiplexing). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks WDM (Wavelength Division Multiplexing).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada WDM (Wavelength Division Multiplexing), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik WDM (Wavelength Division Multiplexing) yang memuat WDM (Wavelength Division Multiplexing): diketahui dan ditanyakan ditulis lebih dulu, pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang diterapkan pada WDM (Wavelength Division Multiplexing) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada WDM (Wavelength Division Multiplexing) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada WDM (Wavelength Division Multiplexing), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem EDFA menguatkan banyak panjang gelombang sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada WDM (Wavelength Division Multiplexing) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (serat kompensasi dispersi (DCF) menekan pelebaran pulsa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian mekanisme di balik WDM (Wavelength Division Multiplexing). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil WDM (Wavelength Division Multiplexing) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik WDM (Wavelength Division Multiplexing)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung WDM (Wavelength Division Multiplexing) pada subbab ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; kerangka kerja terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: WDM (Wavelength Division Multiplexing) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — penguat in-line dipasang tiap 80-100 km. Unsur istilah yang menyusunnya (WDM (Wavelength Division Multiplexing)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik WDM (Wavelength Division Multiplexing) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada WDM (Wavelength Division Multiplexing) bertumpu pada pakem kelompok ini: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal WDM (Wavelength Division Multiplexing) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik WDM (Wavelength Division Multiplexing) diambil kasus yang memuat WDM (Wavelength Division Multiplexing), lalu WDM (Wavelength Division Multiplexing) dikerjakan mengikuti pakem faktor-Q dan BER menilai kualitas tautan optik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data WDM (Wavelength Division Multiplexing) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga WDM (Wavelength Division Multiplexing) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah") dan subbab berikutnya ("Penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme WDM (Wavelength Division Multiplexing) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan mekanisme di balik WDM (Wavelength Division Multiplexing) dengan pakem EDFA menguatkan banyak panjang gelombang sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian mekanisme di balik WDM (Wavelength Division Multiplexing). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil WDM (Wavelength Division Multiplexing) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata dalam mekanisme di balik WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; kerangka kerja terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti WDM (Wavelength Division Multiplexing) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Istilah penyusunnya — WDM (Wavelength Division Multiplexing) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik WDM (Wavelength Division Multiplexing). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur WDM (Wavelength Division Multiplexing) diringkas oleh pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi WDM (Wavelength Division Multiplexing) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus WDM (Wavelength Division Multiplexing) dari awal sampai akhir: rumusan soal, penerapan pakem faktor-Q dan BER menilai kualitas tautan optik pada WDM (Wavelength Division Multiplexing), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data WDM (Wavelength Division Multiplexing) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang WDM (Wavelength Division Multiplexing) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil WDM (Wavelength Division Multiplexing) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada WDM (Wavelength Division Multiplexing) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik WDM (Wavelength Division Multiplexing). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem EDFA menguatkan banyak panjang gelombang sekaligus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian mekanisme di balik WDM (Wavelength Division Multiplexing). Pada akhir subbab, pembaca sanggup membedakan WDM (Wavelength Division Multiplexing) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik WDM (Wavelength Division Multiplexing).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang WDM (Wavelength Division Multiplexing) dalam mekanisme di balik WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti WDM (Wavelength Division Multiplexing) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: EDFA menguatkan banyak panjang gelombang sekaligus. Istilah penyusunnya — WDM (Wavelength Division Multiplexing) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik WDM (Wavelength Division Multiplexing). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur WDM (Wavelength Division Multiplexing) diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi WDM (Wavelength Division Multiplexing) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus WDM (Wavelength Division Multiplexing) dari awal sampai akhir: rumusan soal, penerapan pakem penguat in-line dipasang tiap 80-100 km pada WDM (Wavelength Division Multiplexing), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data WDM (Wavelength Division Multiplexing) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang WDM (Wavelength Division Multiplexing) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan WDM (Wavelength Division Multiplexing) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem faktor-Q dan BER menilai kualitas tautan optik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil WDM (Wavelength Division Multiplexing) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian mekanisme di balik WDM (Wavelength Division Multiplexing). Pada akhir subbab, pembaca sanggup membedakan WDM (Wavelength Division Multiplexing) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik WDM (Wavelength Division Multiplexing).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai WDM (Wavelength Division Multiplexing) dalam mekanisme di balik WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: WDM (Wavelength Division Multiplexing) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Istilah penyusunnya — WDM (Wavelength Division Multiplexing) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik WDM (Wavelength Division Multiplexing). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada WDM (Wavelength Division Multiplexing) bertumpu pada pakem kelompok ini: faktor-Q dan BER menilai kualitas tautan optik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal WDM (Wavelength Division Multiplexing) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik WDM (Wavelength Division Multiplexing) diambil kasus yang memuat WDM (Wavelength Division Multiplexing), lalu WDM (Wavelength Division Multiplexing) dikerjakan mengikuti pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data WDM (Wavelength Division Multiplexing) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga WDM (Wavelength Division Multiplexing) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik WDM (Wavelength Division Multiplexing) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai add/drop multiplexer". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan mekanisme di balik WDM (Wavelength Division Multiplexing) dengan pakem EDFA menguatkan banyak panjang gelombang sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Bukti dan data mengenai add/drop multiplexer</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui pengertian add/drop multiplexer dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar add/drop multiplexer; Mekanisme add/drop multiplexer langkah demi langkah; Penerapan add/drop multiplexer pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai add/drop multiplexer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian add/drop multiplexer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian bukti dan data mengenai add/drop multiplexer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai add/drop multiplexer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian add/drop multiplexer dalam bukti dan data mengenai add/drop multiplexer</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; kerangka kerja terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: add/drop multiplexer dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Unsur istilah yang menyusunnya (add/drop multiplexer) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai add/drop multiplexer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada add/drop multiplexer bertumpu pada pakem kelompok ini: faktor-Q dan BER menilai kualitas tautan optik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal add/drop multiplexer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai add/drop multiplexer diambil kasus yang memuat add/drop multiplexer, lalu add/drop multiplexer dikerjakan mengikuti pakem DWDM memuat puluhan lambda pada pita-C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data add/drop multiplexer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga add/drop multiplexer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai add/drop multiplexer. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, add/drop multiplexer meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai add/drop multiplexer. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai add/drop multiplexer dengan pakem penguat in-line dipasang tiap 80-100 km; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian bukti dan data mengenai add/drop multiplexer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil add/drop multiplexer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai add/drop multiplexer</li>
    <li>Pokok hubungan dasar add/drop multiplexer pada subbab ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti add/drop multiplexer sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Pembaca dikenalkan pada kosakata pokoknya — add/drop multiplexer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai add/drop multiplexer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur add/drop multiplexer diringkas oleh pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi add/drop multiplexer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus add/drop multiplexer dari awal sampai akhir: rumusan soal, penerapan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang pada add/drop multiplexer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data add/drop multiplexer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang add/drop multiplexer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai add/drop multiplexer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian add/drop multiplexer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme add/drop multiplexer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian add/drop multiplexer dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme add/drop multiplexer langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem DWDM memuat puluhan lambda pada pita-C; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil add/drop multiplexer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada add/drop multiplexer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai add/drop multiplexer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penguat in-line dipasang tiap 80-100 km, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme add/drop multiplexer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian bukti dan data mengenai add/drop multiplexer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil add/drop multiplexer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme add/drop multiplexer langkah demi langkah dalam bukti dan data mengenai add/drop multiplexer</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; kerangka kerja terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: add/drop multiplexer dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — faktor-Q dan BER menilai kualitas tautan optik. Pembaca dikenalkan pada kosakata pokoknya — add/drop multiplexer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai add/drop multiplexer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada add/drop multiplexer bertumpu pada pakem kelompok ini: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal add/drop multiplexer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai add/drop multiplexer diambil kasus yang memuat add/drop multiplexer, lalu add/drop multiplexer dikerjakan mengikuti pakem EDFA menguatkan banyak panjang gelombang sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data add/drop multiplexer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga add/drop multiplexer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai add/drop multiplexer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar add/drop multiplexer") dan subbab berikutnya ("Penerapan add/drop multiplexer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan add/drop multiplexer pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai add/drop multiplexer dengan pakem penguat in-line dipasang tiap 80-100 km; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada add/drop multiplexer, kekeliruan khas pembaca adalah tertukar antara add/drop multiplexer dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan add/drop multiplexer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian bukti dan data mengenai add/drop multiplexer. Pada akhir subbab, pembaca sanggup membedakan add/drop multiplexer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai add/drop multiplexer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan add/drop multiplexer pada kasus nyata dalam bukti dan data mengenai add/drop multiplexer</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; kerangka kerja terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti add/drop multiplexer sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Unsur istilah yang menyusunnya (add/drop multiplexer) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai add/drop multiplexer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur add/drop multiplexer diringkas oleh pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi add/drop multiplexer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus add/drop multiplexer dari awal sampai akhir: rumusan soal, penerapan pakem DWDM memuat puluhan lambda pada pita-C pada add/drop multiplexer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data add/drop multiplexer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang add/drop multiplexer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai add/drop multiplexer. Ruang subbab sebelumnya ("Mekanisme add/drop multiplexer langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme add/drop multiplexer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil add/drop multiplexer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada add/drop multiplexer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai add/drop multiplexer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem EDFA menguatkan banyak panjang gelombang sekaligus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian bukti dan data mengenai add/drop multiplexer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai add/drop multiplexer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai add/drop multiplexer dalam bukti dan data mengenai add/drop multiplexer</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; kerangka kerja terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: add/drop multiplexer dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (add/drop multiplexer) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai add/drop multiplexer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada add/drop multiplexer bertumpu pada pakem kelompok ini: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal add/drop multiplexer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai add/drop multiplexer diambil kasus yang memuat add/drop multiplexer, lalu add/drop multiplexer dikerjakan mengikuti pakem penguat in-line dipasang tiap 80-100 km sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data add/drop multiplexer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga add/drop multiplexer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai add/drop multiplexer. Ruang subbab sebelumnya ("Penerapan add/drop multiplexer pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan add/drop multiplexer pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai add/drop multiplexer dengan pakem faktor-Q dan BER menilai kualitas tautan optik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada add/drop multiplexer, kekeliruan khas pembaca adalah tertukar antara add/drop multiplexer dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian bukti dan data mengenai add/drop multiplexer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil add/drop multiplexer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang add/drop multiplexer dalam bukti dan data mengenai add/drop multiplexer</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: add/drop multiplexer dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — EDFA menguatkan banyak panjang gelombang sekaligus. Istilah penyusunnya — add/drop multiplexer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai add/drop multiplexer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada add/drop multiplexer bertumpu pada pakem kelompok ini: faktor-Q dan BER menilai kualitas tautan optik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal add/drop multiplexer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai add/drop multiplexer diambil kasus yang memuat add/drop multiplexer, lalu add/drop multiplexer dikerjakan mengikuti pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data add/drop multiplexer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga add/drop multiplexer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai add/drop multiplexer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai add/drop multiplexer") dan subbab berikutnya ("Sintesis sementara mengenai add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai add/drop multiplexer dengan pakem penguat in-line dipasang tiap 80-100 km; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian bukti dan data mengenai add/drop multiplexer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil add/drop multiplexer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai add/drop multiplexer dalam bukti dan data mengenai add/drop multiplexer</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: add/drop multiplexer dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — regenerasi 1R hanya menguatkan; 3R membentuk ulang. Istilah penyusunnya — add/drop multiplexer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai add/drop multiplexer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada add/drop multiplexer bertumpu pada pakem kelompok ini: faktor-Q dan BER menilai kualitas tautan optik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal add/drop multiplexer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai add/drop multiplexer diambil kasus yang memuat add/drop multiplexer, lalu add/drop multiplexer dikerjakan mengikuti pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data add/drop multiplexer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga add/drop multiplexer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai add/drop multiplexer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai add/drop multiplexer untuk dipakai pada bab berikutnya, "Pendalaman: aplikasi di backbone". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai add/drop multiplexer dengan pakem DWDM memuat puluhan lambda pada pita-C; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Pendalaman: aplikasi di backbone</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui pengertian aplikasi di backbone dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi di backbone; Batas keabsahan dan kegagalan model aplikasi di backbone; Salah tafsir yang lazim mengenai aplikasi di backbone. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi di backbone sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di backbone dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian pendalaman: aplikasi di backbone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di backbone dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi di backbone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di backbone dalam pendalaman: aplikasi di backbone</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; kerangka kerja terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di backbone dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di backbone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi di backbone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di backbone bertumpu pada pakem kelompok ini: EDFA menguatkan banyak panjang gelombang sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di backbone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi di backbone diambil kasus yang memuat aplikasi di backbone, lalu aplikasi di backbone dikerjakan mengikuti pakem faktor-Q dan BER menilai kualitas tautan optik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di backbone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di backbone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi di backbone dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di backbone meletakkan bekal bagi seluruh rangkaian pendalaman: aplikasi di backbone. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi di backbone dengan pakem penguat in-line dipasang tiap 80-100 km; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian pendalaman: aplikasi di backbone. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di backbone tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: aplikasi di backbone</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di backbone pada subbab ini</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; kerangka kerja terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di backbone, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Istilah penyusunnya — aplikasi di backbone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi di backbone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di backbone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di backbone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi di backbone yang memuat aplikasi di backbone: diketahui dan ditanyakan ditulis lebih dulu, pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang diterapkan pada aplikasi di backbone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di backbone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di backbone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi di backbone. Ruang subbab sebelumnya ("Pengertian aplikasi di backbone dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di backbone dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem DWDM memuat puluhan lambda pada pita-C dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian pendalaman: aplikasi di backbone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di backbone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: aplikasi di backbone</li>
    <li>Pokok kegagalan model aplikasi di backbone pada subbab ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di backbone, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Unsur istilah yang menyusunnya (aplikasi di backbone) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi di backbone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di backbone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di backbone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi di backbone yang memuat aplikasi di backbone: diketahui dan ditanyakan ditulis lebih dulu, pakem DWDM memuat puluhan lambda pada pita-C diterapkan pada aplikasi di backbone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di backbone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di backbone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi di backbone. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di backbone") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian pendalaman: aplikasi di backbone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di backbone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di backbone dalam pendalaman: aplikasi di backbone</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di backbone sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Istilah penyusunnya — aplikasi di backbone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi di backbone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di backbone diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di backbone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di backbone dari awal sampai akhir: rumusan soal, penerapan pakem faktor-Q dan BER menilai kualitas tautan optik pada aplikasi di backbone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di backbone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di backbone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi di backbone. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di backbone") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem EDFA menguatkan banyak panjang gelombang sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di backbone sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di backbone rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: aplikasi di backbone. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem DWDM memuat puluhan lambda pada pita-C, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian pendalaman: aplikasi di backbone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di backbone dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi di backbone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di backbone dalam pendalaman: aplikasi di backbone</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di backbone sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Istilah penyusunnya — aplikasi di backbone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi di backbone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di backbone diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di backbone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di backbone dari awal sampai akhir: rumusan soal, penerapan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa pada aplikasi di backbone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di backbone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di backbone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi di backbone. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aplikasi di backbone untuk dipakai pada bab berikutnya, "Pendalaman: CWDM (18 channels)". Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem EDFA menguatkan banyak panjang gelombang sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di backbone sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Pendalaman: CWDM (18 channels)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui besaran penentu dan hubungan dasar CWDM (18 channels); Mekanisme CWDM (18 channels) langkah demi langkah; Bukti, data, dan contoh pendukung CWDM (18 channels); Batas keabsahan dan kegagalan model CWDM (18 channels). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: CWDM (18 channels) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar CWDM (18 channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian pendalaman: CWDM (18 channels). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CWDM (18 channels) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: CWDM (18 channels)</li>
    <li>Pokok hubungan dasar CWDM (18 channels) pada subbab ini</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CWDM (18 channels) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Pembaca dikenalkan pada kosakata pokoknya — CWDM (18 channels) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: CWDM (18 channels), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CWDM (18 channels) diringkas oleh pakem kelompok berikut: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CWDM (18 channels) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CWDM (18 channels) dari awal sampai akhir: rumusan soal, penerapan pakem penguat in-line dipasang tiap 80-100 km pada CWDM (18 channels), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CWDM (18 channels) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CWDM (18 channels) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: CWDM (18 channels) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme CWDM (18 channels) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, CWDM (18 channels) meletakkan bekal bagi seluruh rangkaian pendalaman: CWDM (18 channels). Ke depan, hasilnya diteruskan ke "Mekanisme CWDM (18 channels) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem DWDM memuat puluhan lambda pada pita-C; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CWDM (18 channels) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada CWDM (18 channels) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: CWDM (18 channels). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme CWDM (18 channels) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian pendalaman: CWDM (18 channels). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CWDM (18 channels) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme CWDM (18 channels) langkah demi langkah dalam pendalaman: CWDM (18 channels)</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; kerangka kerja terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CWDM (18 channels) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — CWDM (18 channels) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: CWDM (18 channels). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CWDM (18 channels) bertumpu pada pakem kelompok ini: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CWDM (18 channels) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: CWDM (18 channels) diambil kasus yang memuat CWDM (18 channels), lalu CWDM (18 channels) dikerjakan mengikuti pakem EDFA menguatkan banyak panjang gelombang sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CWDM (18 channels) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CWDM (18 channels) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: CWDM (18 channels). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar CWDM (18 channels)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar CWDM (18 channels)" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung CWDM (18 channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan pendalaman: CWDM (18 channels) dengan pakem faktor-Q dan BER menilai kualitas tautan optik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CWDM (18 channels), kekeliruan khas pembaca adalah tertukar antara CWDM (18 channels) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung CWDM (18 channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian pendalaman: CWDM (18 channels). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai CWDM (18 channels) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: CWDM (18 channels)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung CWDM (18 channels) pada subbab ini</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CWDM (18 channels) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Unsur istilah yang menyusunnya (CWDM (18 channels)) diurai lebih dulu, sebab kekeliruan pada pendalaman: CWDM (18 channels) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CWDM (18 channels) diringkas oleh pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CWDM (18 channels) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CWDM (18 channels) dari awal sampai akhir: rumusan soal, penerapan pakem DWDM memuat puluhan lambda pada pita-C pada CWDM (18 channels), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CWDM (18 channels) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CWDM (18 channels) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: CWDM (18 channels) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme CWDM (18 channels) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme CWDM (18 channels) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model CWDM (18 channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem penguat in-line dipasang tiap 80-100 km; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CWDM (18 channels) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model CWDM (18 channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian pendalaman: CWDM (18 channels). Pada akhir subbab, pembaca sanggup membedakan CWDM (18 channels) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: CWDM (18 channels).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: CWDM (18 channels)</li>
    <li>Pokok kegagalan model CWDM (18 channels) pada subbab ini</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CWDM (18 channels) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — CWDM (18 channels) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: CWDM (18 channels). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CWDM (18 channels) bertumpu pada pakem kelompok ini: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CWDM (18 channels) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: CWDM (18 channels) diambil kasus yang memuat CWDM (18 channels), lalu CWDM (18 channels) dikerjakan mengikuti pakem penguat in-line dipasang tiap 80-100 km sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CWDM (18 channels) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CWDM (18 channels) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: CWDM (18 channels). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung CWDM (18 channels)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung CWDM (18 channels)" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai CWDM (18 channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan pendalaman: CWDM (18 channels) dengan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai CWDM (18 channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian pendalaman: CWDM (18 channels). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CWDM (18 channels) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai CWDM (18 channels) dalam pendalaman: CWDM (18 channels)</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CWDM (18 channels), dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Unsur istilah yang menyusunnya (CWDM (18 channels)) diurai lebih dulu, sebab kekeliruan pada pendalaman: CWDM (18 channels) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CWDM (18 channels).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CWDM (18 channels), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: CWDM (18 channels) yang memuat CWDM (18 channels): diketahui dan ditanyakan ditulis lebih dulu, pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang diterapkan pada CWDM (18 channels) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CWDM (18 channels) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CWDM (18 channels), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: CWDM (18 channels). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model CWDM (18 channels)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model CWDM (18 channels)" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang CWDM (18 channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada CWDM (18 channels) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (EDFA menguatkan banyak panjang gelombang sekaligus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang CWDM (18 channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian pendalaman: CWDM (18 channels). Pada akhir subbab, pembaca sanggup membedakan CWDM (18 channels) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: CWDM (18 channels).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang CWDM (18 channels) dalam pendalaman: CWDM (18 channels)</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; kerangka kerja terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CWDM (18 channels) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: EDFA menguatkan banyak panjang gelombang sekaligus. Istilah penyusunnya — CWDM (18 channels) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: CWDM (18 channels). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CWDM (18 channels) diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CWDM (18 channels) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CWDM (18 channels) dari awal sampai akhir: rumusan soal, penerapan pakem penguat in-line dipasang tiap 80-100 km pada CWDM (18 channels), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CWDM (18 channels) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CWDM (18 channels) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: CWDM (18 channels) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai CWDM (18 channels)") dan subbab berikutnya ("Sintesis sementara mengenai CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai CWDM (18 channels)" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai CWDM (18 channels)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CWDM (18 channels) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai CWDM (18 channels)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CWDM (18 channels) secara tepat dalam rangkaian pendalaman: CWDM (18 channels). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai CWDM (18 channels) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai CWDM (18 channels) dalam pendalaman: CWDM (18 channels)</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CWDM (18 channels) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Istilah penyusunnya — CWDM (18 channels) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: CWDM (18 channels). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CWDM (18 channels) diringkas oleh pakem kelompok berikut: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CWDM (18 channels) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CWDM (18 channels) dari awal sampai akhir: rumusan soal, penerapan pakem DWDM memuat puluhan lambda pada pita-C pada CWDM (18 channels), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CWDM (18 channels) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CWDM (18 channels) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: CWDM (18 channels). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang CWDM (18 channels)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang CWDM (18 channels)" sebagai bekal masuk; tanpa bekal itu, CWDM (18 channels) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: CWDM (18 channels) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang add/drop multiplexer". Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem faktor-Q dan BER menilai kualitas tautan optik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CWDM (18 channels) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Batas keabsahan uraian tentang add/drop multiplexer</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui mekanisme add/drop multiplexer langkah demi langkah; Bukti, data, dan contoh pendukung add/drop multiplexer; Penerapan add/drop multiplexer pada kasus nyata; Pertanyaan terbuka terkait add/drop multiplexer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang add/drop multiplexer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme add/drop multiplexer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian batas keabsahan uraian tentang add/drop multiplexer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok add/drop multiplexer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme add/drop multiplexer langkah demi langkah dalam batas keabsahan uraian tentang add/drop multiplexer</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti add/drop multiplexer sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Istilah penyusunnya — add/drop multiplexer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang add/drop multiplexer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur add/drop multiplexer diringkas oleh pakem kelompok berikut: faktor-Q dan BER menilai kualitas tautan optik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi add/drop multiplexer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus add/drop multiplexer dari awal sampai akhir: rumusan soal, penerapan pakem EDFA menguatkan banyak panjang gelombang sekaligus pada add/drop multiplexer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data add/drop multiplexer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang add/drop multiplexer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang add/drop multiplexer dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, add/drop multiplexer meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang add/drop multiplexer. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem DWDM memuat puluhan lambda pada pita-C; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil add/drop multiplexer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada add/drop multiplexer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang add/drop multiplexer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem faktor-Q dan BER menilai kualitas tautan optik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian batas keabsahan uraian tentang add/drop multiplexer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil add/drop multiplexer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang add/drop multiplexer</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung add/drop multiplexer pada subbab ini</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti add/drop multiplexer sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Pembaca dikenalkan pada kosakata pokoknya — add/drop multiplexer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang add/drop multiplexer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur add/drop multiplexer diringkas oleh pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi add/drop multiplexer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus add/drop multiplexer dari awal sampai akhir: rumusan soal, penerapan pakem EDFA menguatkan banyak panjang gelombang sekaligus pada add/drop multiplexer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data add/drop multiplexer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang add/drop multiplexer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang add/drop multiplexer. Ruang subbab sebelumnya ("Mekanisme add/drop multiplexer langkah demi langkah") dan subbab berikutnya ("Penerapan add/drop multiplexer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme add/drop multiplexer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan add/drop multiplexer pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem penguat in-line dipasang tiap 80-100 km; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil add/drop multiplexer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan add/drop multiplexer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian batas keabsahan uraian tentang add/drop multiplexer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai add/drop multiplexer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan add/drop multiplexer pada kasus nyata dalam batas keabsahan uraian tentang add/drop multiplexer</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah add/drop multiplexer, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Unsur istilah yang menyusunnya (add/drop multiplexer) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang add/drop multiplexer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks add/drop multiplexer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada add/drop multiplexer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang add/drop multiplexer yang memuat add/drop multiplexer: diketahui dan ditanyakan ditulis lebih dulu, pakem faktor-Q dan BER menilai kualitas tautan optik diterapkan pada add/drop multiplexer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada add/drop multiplexer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada add/drop multiplexer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang add/drop multiplexer. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung add/drop multiplexer") dan subbab berikutnya ("Pertanyaan terbuka terkait add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada add/drop multiplexer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (DWDM memuat puluhan lambda pada pita-C); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian batas keabsahan uraian tentang add/drop multiplexer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil add/drop multiplexer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait add/drop multiplexer dalam batas keabsahan uraian tentang add/drop multiplexer</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: add/drop multiplexer dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — regenerasi 1R hanya menguatkan; 3R membentuk ulang. Istilah penyusunnya — add/drop multiplexer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang add/drop multiplexer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada add/drop multiplexer bertumpu pada pakem kelompok ini: EDFA menguatkan banyak panjang gelombang sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal add/drop multiplexer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang add/drop multiplexer diambil kasus yang memuat add/drop multiplexer, lalu add/drop multiplexer dikerjakan mengikuti pakem faktor-Q dan BER menilai kualitas tautan optik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data add/drop multiplexer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga add/drop multiplexer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang add/drop multiplexer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan add/drop multiplexer pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan add/drop multiplexer pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang add/drop multiplexer dengan pakem penguat in-line dipasang tiap 80-100 km; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian batas keabsahan uraian tentang add/drop multiplexer. Pada akhir subbab, pembaca sanggup membedakan add/drop multiplexer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang add/drop multiplexer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang add/drop multiplexer dalam batas keabsahan uraian tentang add/drop multiplexer</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: add/drop multiplexer dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — regenerasi 1R hanya menguatkan; 3R membentuk ulang. Pembaca dikenalkan pada kosakata pokoknya — add/drop multiplexer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang add/drop multiplexer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada add/drop multiplexer bertumpu pada pakem kelompok ini: DWDM memuat puluhan lambda pada pita-C. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal add/drop multiplexer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang add/drop multiplexer diambil kasus yang memuat add/drop multiplexer, lalu add/drop multiplexer dikerjakan mengikuti pakem penguat in-line dipasang tiap 80-100 km sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data add/drop multiplexer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga add/drop multiplexer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang add/drop multiplexer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait add/drop multiplexer") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang add/drop multiplexer dengan pakem faktor-Q dan BER menilai kualitas tautan optik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian batas keabsahan uraian tentang add/drop multiplexer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil add/drop multiplexer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan add/drop multiplexer dalam batas keabsahan uraian tentang add/drop multiplexer</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; dimensi hitung terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah add/drop multiplexer, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Unsur istilah yang menyusunnya (add/drop multiplexer) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang add/drop multiplexer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks add/drop multiplexer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada add/drop multiplexer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang add/drop multiplexer yang memuat add/drop multiplexer: diketahui dan ditanyakan ditulis lebih dulu, pakem faktor-Q dan BER menilai kualitas tautan optik diterapkan pada add/drop multiplexer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada add/drop multiplexer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada add/drop multiplexer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang add/drop multiplexer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang add/drop multiplexer") dan subbab berikutnya ("Sintesis sementara mengenai add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai add/drop multiplexer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem DWDM memuat puluhan lambda pada pita-C dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada add/drop multiplexer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (regenerasi 1R hanya menguatkan; 3R membentuk ulang); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai add/drop multiplexer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan add/drop multiplexer secara tepat dalam rangkaian batas keabsahan uraian tentang add/drop multiplexer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai add/drop multiplexer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai add/drop multiplexer dalam batas keabsahan uraian tentang add/drop multiplexer</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah add/drop multiplexer, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Pembaca dikenalkan pada kosakata pokoknya — add/drop multiplexer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang add/drop multiplexer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks add/drop multiplexer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada add/drop multiplexer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang add/drop multiplexer yang memuat add/drop multiplexer: diketahui dan ditanyakan ditulis lebih dulu, pakem faktor-Q dan BER menilai kualitas tautan optik diterapkan pada add/drop multiplexer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada add/drop multiplexer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada add/drop multiplexer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang add/drop multiplexer. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan add/drop multiplexer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan add/drop multiplexer" sebagai bekal masuk; tanpa bekal itu, add/drop multiplexer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang add/drop multiplexer untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi di backbone". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Pertanyaan terbuka seputar aplikasi di backbone</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di backbone; Mekanisme aplikasi di backbone langkah demi langkah; Penerapan aplikasi di backbone pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di backbone. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi di backbone sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi di backbone. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di backbone tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar aplikasi di backbone</li>
    <li>Pokok hubungan dasar aplikasi di backbone pada subbab ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; kerangka kerja terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di backbone dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — EDFA menguatkan banyak panjang gelombang sekaligus. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di backbone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi di backbone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di backbone bertumpu pada pakem kelompok ini: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di backbone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi di backbone diambil kasus yang memuat aplikasi di backbone, lalu aplikasi di backbone dikerjakan mengikuti pakem penguat in-line dipasang tiap 80-100 km sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di backbone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di backbone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi di backbone. Ruang subbab berikutnya ("Mekanisme aplikasi di backbone langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di backbone meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi di backbone. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di backbone langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi di backbone dengan pakem DWDM memuat puluhan lambda pada pita-C; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di backbone, kekeliruan khas pembaca adalah tertukar antara aplikasi di backbone dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di backbone langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi di backbone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di backbone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di backbone langkah demi langkah dalam pertanyaan terbuka seputar aplikasi di backbone</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; kerangka kerja terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di backbone sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di backbone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi di backbone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di backbone diringkas oleh pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di backbone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di backbone dari awal sampai akhir: rumusan soal, penerapan pakem faktor-Q dan BER menilai kualitas tautan optik pada aplikasi di backbone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di backbone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di backbone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi di backbone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di backbone") dan subbab berikutnya ("Penerapan aplikasi di backbone pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di backbone pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di backbone sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di backbone rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar aplikasi di backbone. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penguat in-line dipasang tiap 80-100 km, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di backbone pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi di backbone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di backbone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di backbone pada kasus nyata dalam pertanyaan terbuka seputar aplikasi di backbone</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di backbone sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di backbone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi di backbone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di backbone diringkas oleh pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di backbone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di backbone dari awal sampai akhir: rumusan soal, penerapan pakem DWDM memuat puluhan lambda pada pita-C pada aplikasi di backbone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di backbone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di backbone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi di backbone. Ruang subbab sebelumnya ("Mekanisme aplikasi di backbone langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di backbone langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem faktor-Q dan BER menilai kualitas tautan optik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di backbone sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di backbone rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar aplikasi di backbone. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem EDFA menguatkan banyak panjang gelombang sekaligus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi di backbone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di backbone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar aplikasi di backbone</li>
    <li>Pokok kegagalan model aplikasi di backbone pada subbab ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di backbone sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: faktor-Q dan BER menilai kualitas tautan optik. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di backbone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi di backbone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di backbone diringkas oleh pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di backbone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di backbone dari awal sampai akhir: rumusan soal, penerapan pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa pada aplikasi di backbone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di backbone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di backbone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi di backbone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di backbone pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di backbone pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di backbone sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi di backbone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di backbone dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi di backbone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di backbone dalam pertanyaan terbuka seputar aplikasi di backbone</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; kerangka kerja terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di backbone sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Unsur istilah yang menyusunnya (aplikasi di backbone) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi di backbone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di backbone diringkas oleh pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di backbone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di backbone dari awal sampai akhir: rumusan soal, penerapan pakem DWDM memuat puluhan lambda pada pita-C pada aplikasi di backbone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di backbone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di backbone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi di backbone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di backbone") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem penguat in-line dipasang tiap 80-100 km; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di backbone sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di backbone rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar aplikasi di backbone. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem EDFA menguatkan banyak panjang gelombang sekaligus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi di backbone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di backbone dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi di backbone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di backbone dalam pertanyaan terbuka seputar aplikasi di backbone</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di backbone, dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di backbone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi di backbone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di backbone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di backbone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi di backbone yang memuat aplikasi di backbone: diketahui dan ditanyakan ditulis lebih dulu, pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa diterapkan pada aplikasi di backbone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di backbone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di backbone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi di backbone. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di backbone") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di backbone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di backbone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di backbone secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi di backbone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di backbone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di backbone dalam pertanyaan terbuka seputar aplikasi di backbone</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; kerangka kerja terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di backbone dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — regenerasi 1R hanya menguatkan; 3R membentuk ulang. Istilah penyusunnya — aplikasi di backbone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi di backbone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di backbone bertumpu pada pakem kelompok ini: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di backbone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi di backbone diambil kasus yang memuat aplikasi di backbone, lalu aplikasi di backbone dikerjakan mengikuti pakem penguat in-line dipasang tiap 80-100 km sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di backbone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di backbone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi di backbone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di backbone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di backbone" sebagai bekal masuk; tanpa bekal itu, aplikasi di backbone kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi di backbone untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing)". Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi di backbone dengan pakem DWDM memuat puluhan lambda pada pita-C; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing); Batas keabsahan dan kegagalan model WDM (Wavelength Division Multiplexing); Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing); Teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai WDM (Wavelength Division Multiplexing) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung WDM (Wavelength Division Multiplexing) pada subbab ini</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah WDM (Wavelength Division Multiplexing), dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: EDFA menguatkan banyak panjang gelombang sekaligus. Pembaca dikenalkan pada kosakata pokoknya — WDM (Wavelength Division Multiplexing) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks WDM (Wavelength Division Multiplexing).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada WDM (Wavelength Division Multiplexing), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing) yang memuat WDM (Wavelength Division Multiplexing): diketahui dan ditanyakan ditulis lebih dulu, pakem penguat in-line dipasang tiap 80-100 km diterapkan pada WDM (Wavelength Division Multiplexing) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada WDM (Wavelength Division Multiplexing) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada WDM (Wavelength Division Multiplexing), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, WDM (Wavelength Division Multiplexing) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem faktor-Q dan BER menilai kualitas tautan optik dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing). Pada akhir subbab, pembaca sanggup membedakan WDM (Wavelength Division Multiplexing) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing)</li>
    <li>Pokok kegagalan model WDM (Wavelength Division Multiplexing) pada subbab ini</li>
    <li>Kerangka: serat kompensasi dispersi (DCF) menekan pelebaran pulsa; kerangka kerja terkait: regenerasi 1R hanya menguatkan; 3R membentuk ulang</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti WDM (Wavelength Division Multiplexing) sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Pembaca dikenalkan pada kosakata pokoknya — WDM (Wavelength Division Multiplexing) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur WDM (Wavelength Division Multiplexing) diringkas oleh pakem kelompok berikut: penguat in-line dipasang tiap 80-100 km. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi WDM (Wavelength Division Multiplexing) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus WDM (Wavelength Division Multiplexing) dari awal sampai akhir: rumusan soal, penerapan pakem EDFA menguatkan banyak panjang gelombang sekaligus pada WDM (Wavelength Division Multiplexing), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data WDM (Wavelength Division Multiplexing) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang WDM (Wavelength Division Multiplexing) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem faktor-Q dan BER menilai kualitas tautan optik; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil WDM (Wavelength Division Multiplexing) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai WDM (Wavelength Division Multiplexing) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing) dalam pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; dimensi hitung terkait: DWDM memuat puluhan lambda pada pita-C</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: WDM (Wavelength Division Multiplexing) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — regenerasi 1R hanya menguatkan; 3R membentuk ulang. Pembaca dikenalkan pada kosakata pokoknya — WDM (Wavelength Division Multiplexing) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada WDM (Wavelength Division Multiplexing) bertumpu pada pakem kelompok ini: EDFA menguatkan banyak panjang gelombang sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal WDM (Wavelength Division Multiplexing) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing) diambil kasus yang memuat WDM (Wavelength Division Multiplexing), lalu WDM (Wavelength Division Multiplexing) dikerjakan mengikuti pakem DWDM memuat puluhan lambda pada pita-C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data WDM (Wavelength Division Multiplexing) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga WDM (Wavelength Division Multiplexing) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model WDM (Wavelength Division Multiplexing)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing) dengan pakem penguat in-line dipasang tiap 80-100 km; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada WDM (Wavelength Division Multiplexing), kekeliruan khas pembaca adalah tertukar antara WDM (Wavelength Division Multiplexing) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok WDM (Wavelength Division Multiplexing) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing) dalam pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: WDM (Wavelength Division Multiplexing) dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (WDM (Wavelength Division Multiplexing)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada WDM (Wavelength Division Multiplexing) bertumpu pada pakem kelompok ini: faktor-Q dan BER menilai kualitas tautan optik. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal WDM (Wavelength Division Multiplexing) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing) diambil kasus yang memuat WDM (Wavelength Division Multiplexing), lalu WDM (Wavelength Division Multiplexing) dikerjakan mengikuti pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data WDM (Wavelength Division Multiplexing) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga WDM (Wavelength Division Multiplexing) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)") dan subbab berikutnya ("Sintesis sementara mengenai WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai WDM (Wavelength Division Multiplexing)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing) dengan pakem EDFA menguatkan banyak panjang gelombang sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada WDM (Wavelength Division Multiplexing), kekeliruan khas pembaca adalah tertukar antara WDM (Wavelength Division Multiplexing) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai WDM (Wavelength Division Multiplexing)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan WDM (Wavelength Division Multiplexing) secara tepat dalam rangkaian pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai WDM (Wavelength Division Multiplexing) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai WDM (Wavelength Division Multiplexing) dalam pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing)</li>
    <li>Kerangka: faktor-Q dan BER menilai kualitas tautan optik; kerangka kerja terkait: EDFA menguatkan banyak panjang gelombang sekaligus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah WDM (Wavelength Division Multiplexing), dibaca persis dalam pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: penguat in-line dipasang tiap 80-100 km. Unsur istilah yang menyusunnya (WDM (Wavelength Division Multiplexing)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: DWDM memuat puluhan lambda pada pita-C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks WDM (Wavelength Division Multiplexing).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada WDM (Wavelength Division Multiplexing), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing) yang memuat WDM (Wavelength Division Multiplexing): diketahui dan ditanyakan ditulis lebih dulu, pakem faktor-Q dan BER menilai kualitas tautan optik diterapkan pada WDM (Wavelength Division Multiplexing) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada WDM (Wavelength Division Multiplexing) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada WDM (Wavelength Division Multiplexing), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan WDM (Wavelength Division Multiplexing)" sebagai bekal masuk; tanpa bekal itu, WDM (Wavelength Division Multiplexing) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar WDM (Wavelength Division Multiplexing) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing". Pada peta cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, pokok ini bertumpu pada pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "WDM dan DWDM: Multiplexing" (Bidang Kelistrikan, cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, kelompok Jaringan Transport dan Komunikasi Serat Optik). Isi bab bergerak melalui salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: faktor-Q dan BER menilai kualitas tautan optik. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem EDFA menguatkan banyak panjang gelombang sekaligus pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem faktor-Q dan BER menilai kualitas tautan optik, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; kerangka kerja terkait: penguat in-line dipasang tiap 80-100 km</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: serat kompensasi dispersi (DCF) menekan pelebaran pulsa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem penguat in-line dipasang tiap 80-100 km pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem EDFA menguatkan banyak panjang gelombang sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: penguat in-line dipasang tiap 80-100 km; kerangka kerja terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: penguat in-line dipasang tiap 80-100 km. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem faktor-Q dan BER menilai kualitas tautan optik sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing dengan pakem EDFA menguatkan banyak panjang gelombang sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: regenerasi 1R hanya menguatkan; 3R membentuk ulang; kerangka kerja terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: regenerasi 1R hanya menguatkan; 3R membentuk ulang. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem EDFA menguatkan banyak panjang gelombang sekaligus pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem penguat in-line dipasang tiap 80-100 km; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: EDFA menguatkan banyak panjang gelombang sekaligus; dimensi hitung terkait: faktor-Q dan BER menilai kualitas tautan optik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Jaringan Transport dan Komunikasi Serat Optik: DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: EDFA menguatkan banyak panjang gelombang sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem penguat in-line dipasang tiap 80-100 km pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal ditopang oleh pakem regenerasi 1R hanya menguatkan; 3R membentuk ulang; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: DWDM memuat puluhan lambda pada pita-C; dimensi hitung terkait: serat kompensasi dispersi (DCF) menekan pelebaran pulsa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Jaringan Transport dan Komunikasi Serat Optik — DWDM memuat puluhan lambda pada pita-C. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: EDFA menguatkan banyak panjang gelombang sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem serat kompensasi dispersi (DCF) menekan pelebaran pulsa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Jaringan Transport dan Komunikasi Serat Optik. Dalam susunan cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: WDM dan DWDM: Multiplexing dengan pakem faktor-Q dan BER menilai kualitas tautan optik; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
