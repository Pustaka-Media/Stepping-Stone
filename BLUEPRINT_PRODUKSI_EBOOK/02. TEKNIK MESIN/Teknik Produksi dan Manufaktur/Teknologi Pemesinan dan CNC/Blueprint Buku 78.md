<h1>CNC dari Nol: Sumbu, G-Code, dan M-Code</h1>

<h2>Daftar Bab Buku 78</h2>

<p><strong>Batas Cakupan:</strong> Mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary); G-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, M30); offset kerja dan tool offset; DNC dan program transfer; simulasi kering (dry run) dan keselamatan saat menjalankan program; contoh program bubut CNC sederhana; perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik Produksi dan Manufaktur)). TIDAK membahas CAD/CAM dan pemrograman otomatis (milik Buku 79 (Teknik Produksi dan Manufaktur)), tidak membahas perancangan kontrol mesin elektronik (milik bidang 04 KELISTRIKAN), dan tidak membahas sinkronisasi multi-channel penuh (di luar cakupan seri ini)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: kekasaran permukaan memburuk dengan feed besar. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: M03/M04/M05 mengatur arah dan henti spindel. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem umur pahat Taylor: V T^n = C pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem G90 absolut; G91 inkremental; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem M03/M04/M05 mengatur arah dan henti spindel, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: laju penghasilan geram menentukan waktu pemesinan. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: M03/M04/M05 mengatur arah dan henti spindel. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem putaran spindel n = 1000 Cs / (pi D) pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem kekasaran permukaan memburuk dengan feed besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem M03/M04/M05 mengatur arah dan henti spindel, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — M03/M04/M05 mengatur arah dan henti spindel. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: laju penghasilan geram menentukan waktu pemesinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem G96 kecepatan potong konstan; G97 putaran konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code dengan pakem umur pahat Taylor: V T^n = C; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G90 absolut; G91 inkremental. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: M03/M04/M05 mengatur arah dan henti spindel. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem G96 kecepatan potong konstan; G97 putaran konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code dengan pakem putaran spindel n = 1000 Cs / (pi D); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — M03/M04/M05 mengatur arah dan henti spindel. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: laju penghasilan geram menentukan waktu pemesinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem umur pahat Taylor: V T^n = C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code dengan pakem G90 absolut; G91 inkremental; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: putaran spindel n = 1000 Cs / (pi D). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem kekasaran permukaan memburuk dengan feed besar diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem laju penghasilan geram menentukan waktu pemesinan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — laju penghasilan geram menentukan waktu pemesinan. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kekasaran permukaan memburuk dengan feed besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem M03/M04/M05 mengatur arah dan henti spindel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan". Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code dengan pakem G90 absolut; G91 inkremental; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian simulasi kering (dry run) dan keselamatan saat menjalankan dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar simulasi kering (dry run) dan keselamatan saat menjalankan; Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan; Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian simulasi kering (dry run) dan keselamatan saat menjalankan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simulasi kering (dry run) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian simulasi kering (dry run) dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi kering (dry run) dan keselamatan saat menjalankan sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: laju penghasilan geram menentukan waktu pemesinan. Pembaca dikenalkan pada kosakata pokoknya — simulasi kering (dry run); keselamatan saat menjalankan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi kering (dry run) dan keselamatan saat menjalankan diringkas oleh pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi kering (dry run) dan keselamatan saat menjalankan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi kering (dry run) dari awal sampai akhir: rumusan soal, penerapan pakem umur pahat Taylor: V T^n = C pada simulasi kering (dry run) dan keselamatan saat menjalankan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi kering (dry run) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi kering (dry run) dan keselamatan saat menjalankan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, simulasi kering (dry run) dan keselamatan saat menjalankan meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar simulasi kering (dry run) dan keselamatan saat menjalankan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem putaran spindel n = 1000 Cs / (pi D); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi kering (dry run) dan keselamatan saat menjalankan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simulasi kering (dry run) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok hubungan dasar simulasi kering (dry run) pada subbab ini</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi kering (dry run) dan keselamatan saat menjalankan sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: umur pahat Taylor: V T^n = C. Istilah penyusunnya — simulasi kering (dry run); keselamatan saat menjalankan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi kering (dry run) dan keselamatan saat menjalankan diringkas oleh pakem kelompok berikut: laju penghasilan geram menentukan waktu pemesinan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi kering (dry run) dan keselamatan saat menjalankan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi kering (dry run) dari awal sampai akhir: rumusan soal, penerapan pakem kekasaran permukaan memburuk dengan feed besar pada simulasi kering (dry run) dan keselamatan saat menjalankan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi kering (dry run) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi kering (dry run) dan keselamatan saat menjalankan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Pengertian simulasi kering (dry run) dan keselamatan saat menjalankan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian simulasi kering (dry run) dan keselamatan saat menjalankan dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, simulasi kering (dry run) dan keselamatan saat menjalankan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem G90 absolut; G91 inkremental; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi kering (dry run) dan keselamatan saat menjalankan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada simulasi kering (dry run) dan keselamatan saat menjalankan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem laju penghasilan geram menentukan waktu pemesinan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simulasi kering (dry run) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung simulasi kering (dry run) pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi kering (dry run) dan keselamatan saat menjalankan sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: G96 kecepatan potong konstan; G97 putaran konstan. Unsur istilah yang menyusunnya (simulasi kering (dry run); keselamatan saat menjalankan) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi kering (dry run) dan keselamatan saat menjalankan diringkas oleh pakem kelompok berikut: laju penghasilan geram menentukan waktu pemesinan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi kering (dry run) dan keselamatan saat menjalankan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi kering (dry run) dari awal sampai akhir: rumusan soal, penerapan pakem M03/M04/M05 mengatur arah dan henti spindel pada simulasi kering (dry run) dan keselamatan saat menjalankan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi kering (dry run) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi kering (dry run) dan keselamatan saat menjalankan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar simulasi kering (dry run) dan keselamatan saat menjalankan" sebagai bekal masuk; tanpa bekal itu, simulasi kering (dry run) dan keselamatan saat menjalankan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem umur pahat Taylor: V T^n = C; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi kering (dry run) dan keselamatan saat menjalankan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simulasi kering (dry run) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok kegagalan model simulasi kering (dry run) pada subbab ini</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simulasi kering (dry run) dan keselamatan saat menjalankan, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: umur pahat Taylor: V T^n = C. Unsur istilah yang menyusunnya (simulasi kering (dry run); keselamatan saat menjalankan) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kekasaran permukaan memburuk dengan feed besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simulasi kering (dry run) dan keselamatan saat menjalankan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simulasi kering (dry run) dan keselamatan saat menjalankan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan yang memuat simulasi kering (dry run): diketahui dan ditanyakan ditulis lebih dulu, pakem laju penghasilan geram menentukan waktu pemesinan diterapkan pada simulasi kering (dry run) dan keselamatan saat menjalankan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simulasi kering (dry run) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simulasi kering (dry run) dan keselamatan saat menjalankan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan" sebagai bekal masuk; tanpa bekal itu, simulasi kering (dry run) dan keselamatan saat menjalankan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem G96 kecepatan potong konstan; G97 putaran konstan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simulasi kering (dry run) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai simulasi kering (dry run) dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simulasi kering (dry run) dan keselamatan saat menjalankan, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Istilah penyusunnya — simulasi kering (dry run); keselamatan saat menjalankan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simulasi kering (dry run) dan keselamatan saat menjalankan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simulasi kering (dry run) dan keselamatan saat menjalankan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan yang memuat simulasi kering (dry run): diketahui dan ditanyakan ditulis lebih dulu, pakem kekasaran permukaan memburuk dengan feed besar diterapkan pada simulasi kering (dry run) dan keselamatan saat menjalankan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simulasi kering (dry run) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simulasi kering (dry run) dan keselamatan saat menjalankan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Sejarah singkat pemahaman tentang simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan" sebagai bekal masuk; tanpa bekal itu, simulasi kering (dry run) dan keselamatan saat menjalankan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang simulasi kering (dry run) dan keselamatan saat menjalankan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem putaran spindel n = 1000 Cs / (pi D) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada simulasi kering (dry run) dan keselamatan saat menjalankan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (G96 kecepatan potong konstan; G97 putaran konstan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Pada akhir subbab, pembaca sanggup membedakan simulasi kering (dry run) dari keselamatan saat menjalankan dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang simulasi kering (dry run) dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi kering (dry run) dan keselamatan saat menjalankan sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: laju penghasilan geram menentukan waktu pemesinan. Istilah penyusunnya — simulasi kering (dry run); keselamatan saat menjalankan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi kering (dry run) dan keselamatan saat menjalankan diringkas oleh pakem kelompok berikut: kekasaran permukaan memburuk dengan feed besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi kering (dry run) dan keselamatan saat menjalankan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi kering (dry run) dari awal sampai akhir: rumusan soal, penerapan pakem putaran spindel n = 1000 Cs / (pi D) pada simulasi kering (dry run) dan keselamatan saat menjalankan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi kering (dry run) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi kering (dry run) dan keselamatan saat menjalankan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan" sebagai bekal masuk; tanpa bekal itu, simulasi kering (dry run) dan keselamatan saat menjalankan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem M03/M04/M05 mengatur arah dan henti spindel; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi kering (dry run) dan keselamatan saat menjalankan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simulasi kering (dry run) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan simulasi kering (dry run) dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi kering (dry run) dan keselamatan saat menjalankan sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Istilah penyusunnya — simulasi kering (dry run); keselamatan saat menjalankan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi kering (dry run) dan keselamatan saat menjalankan diringkas oleh pakem kelompok berikut: laju penghasilan geram menentukan waktu pemesinan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi kering (dry run) dan keselamatan saat menjalankan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi kering (dry run) dari awal sampai akhir: rumusan soal, penerapan pakem putaran spindel n = 1000 Cs / (pi D) pada simulasi kering (dry run) dan keselamatan saat menjalankan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi kering (dry run) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi kering (dry run) dan keselamatan saat menjalankan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang simulasi kering (dry run) dan keselamatan saat menjalankan" sebagai bekal masuk; tanpa bekal itu, simulasi kering (dry run) dan keselamatan saat menjalankan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik". Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem kekasaran permukaan memburuk dengan feed besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi kering (dry run) dan keselamatan saat menjalankan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada simulasi kering (dry run) dan keselamatan saat menjalankan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem laju penghasilan geram menentukan waktu pemesinan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik; Bukti, data, dan contoh pendukung perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik; Batas keabsahan dan kegagalan model perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G96 kecepatan potong konstan; G97 putaran konstan. Unsur istilah yang menyusunnya (perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik bertumpu pada pakem kelompok ini: M03/M04/M05 mengatur arah dan henti spindel. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diambil kasus yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dikerjakan mengikuti pakem laju penghasilan geram menentukan waktu pemesinan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan pakem G90 absolut; G91 inkremental; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — putaran spindel n = 1000 Cs / (pi D). Pembaca dikenalkan pada kosakata pokoknya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik bertumpu pada pakem kelompok ini: laju penghasilan geram menentukan waktu pemesinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diambil kasus yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dikerjakan mengikuti pakem M03/M04/M05 mengatur arah dan henti spindel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan pakem G90 absolut; G91 inkremental; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, kekeliruan khas pembaca adalah tertukar antara perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G96 kecepatan potong konstan; G97 putaran konstan. Istilah penyusunnya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kekasaran permukaan memburuk dengan feed besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik: diketahui dan ditanyakan ditulis lebih dulu, pakem laju penghasilan geram menentukan waktu pemesinan diterapkan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Batas keabsahan dan kegagalan model perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem putaran spindel n = 1000 Cs / (pi D) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok kegagalan model perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: kekasaran permukaan memburuk dengan feed besar. Istilah penyusunnya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diringkas oleh pakem kelompok berikut: G90 absolut; G91 inkremental. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari awal sampai akhir: rumusan soal, penerapan pakem putaran spindel n = 1000 Cs / (pi D) pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem G96 kecepatan potong konstan; G97 putaran konstan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — kekasaran permukaan memburuk dengan feed besar. Pembaca dikenalkan pada kosakata pokoknya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik bertumpu pada pakem kelompok ini: M03/M04/M05 mengatur arah dan henti spindel. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diambil kasus yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dikerjakan mengikuti pakem umur pahat Taylor: V T^n = C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan pakem laju penghasilan geram menentukan waktu pemesinan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: umur pahat Taylor: V T^n = C. Istilah penyusunnya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diringkas oleh pakem kelompok berikut: putaran spindel n = 1000 Cs / (pi D). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari awal sampai akhir: rumusan soal, penerapan pakem G96 kecepatan potong konstan; G97 putaran konstan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik untuk dipakai pada bab berikutnya, "Keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem G90 absolut; G91 inkremental; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui besaran penentu dan hubungan dasar contoh program bubut CNC sederhana; Mekanisme contoh program bubut CNC sederhana langkah demi langkah; Penerapan contoh program bubut CNC sederhana pada kasus nyata; Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh program bubut CNC sederhana — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar contoh program bubut CNC sederhana pada subbab ini</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh program bubut CNC sederhana dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — putaran spindel n = 1000 Cs / (pi D). Unsur istilah yang menyusunnya (contoh program bubut CNC sederhana) diurai lebih dulu, sebab kekeliruan pada keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh program bubut CNC sederhana bertumpu pada pakem kelompok ini: M03/M04/M05 mengatur arah dan henti spindel. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh program bubut CNC sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini diambil kasus yang memuat contoh program bubut CNC sederhana, lalu contoh program bubut CNC sederhana dikerjakan mengikuti pakem umur pahat Taylor: V T^n = C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh program bubut CNC sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh program bubut CNC sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Mekanisme contoh program bubut CNC sederhana langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh program bubut CNC sederhana meletakkan bekal bagi seluruh rangkaian keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme contoh program bubut CNC sederhana langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini dengan pakem laju penghasilan geram menentukan waktu pemesinan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh program bubut CNC sederhana, kekeliruan khas pembaca adalah tertukar antara contoh program bubut CNC sederhana dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme contoh program bubut CNC sederhana langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh program bubut CNC sederhana tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme contoh program bubut CNC sederhana langkah demi langkah dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh program bubut CNC sederhana dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — putaran spindel n = 1000 Cs / (pi D). Pembaca dikenalkan pada kosakata pokoknya — contoh program bubut CNC sederhana — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh program bubut CNC sederhana bertumpu pada pakem kelompok ini: kekasaran permukaan memburuk dengan feed besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh program bubut CNC sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini diambil kasus yang memuat contoh program bubut CNC sederhana, lalu contoh program bubut CNC sederhana dikerjakan mengikuti pakem G96 kecepatan potong konstan; G97 putaran konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh program bubut CNC sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh program bubut CNC sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar contoh program bubut CNC sederhana") dan subbab berikutnya ("Penerapan contoh program bubut CNC sederhana pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar contoh program bubut CNC sederhana" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan contoh program bubut CNC sederhana pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini dengan pakem laju penghasilan geram menentukan waktu pemesinan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh program bubut CNC sederhana, kekeliruan khas pembaca adalah tertukar antara contoh program bubut CNC sederhana dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan contoh program bubut CNC sederhana pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan contoh program bubut CNC sederhana dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan contoh program bubut CNC sederhana pada kasus nyata dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh program bubut CNC sederhana sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: G90 absolut; G91 inkremental. Istilah penyusunnya — contoh program bubut CNC sederhana — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh program bubut CNC sederhana diringkas oleh pakem kelompok berikut: putaran spindel n = 1000 Cs / (pi D). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh program bubut CNC sederhana pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh program bubut CNC sederhana dari awal sampai akhir: rumusan soal, penerapan pakem umur pahat Taylor: V T^n = C pada contoh program bubut CNC sederhana, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh program bubut CNC sederhana yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh program bubut CNC sederhana dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme contoh program bubut CNC sederhana langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme contoh program bubut CNC sederhana langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem laju penghasilan geram menentukan waktu pemesinan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh program bubut CNC sederhana sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh program bubut CNC sederhana rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem putaran spindel n = 1000 Cs / (pi D), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh program bubut CNC sederhana dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model contoh program bubut CNC sederhana pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh program bubut CNC sederhana dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — putaran spindel n = 1000 Cs / (pi D). Pembaca dikenalkan pada kosakata pokoknya — contoh program bubut CNC sederhana — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh program bubut CNC sederhana bertumpu pada pakem kelompok ini: G90 absolut; G91 inkremental. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh program bubut CNC sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini diambil kasus yang memuat contoh program bubut CNC sederhana, lalu contoh program bubut CNC sederhana dikerjakan mengikuti pakem laju penghasilan geram menentukan waktu pemesinan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh program bubut CNC sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh program bubut CNC sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan contoh program bubut CNC sederhana pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan contoh program bubut CNC sederhana pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai contoh program bubut CNC sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini dengan pakem kekasaran permukaan memburuk dengan feed besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan contoh program bubut CNC sederhana dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai contoh program bubut CNC sederhana dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh program bubut CNC sederhana dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — putaran spindel n = 1000 Cs / (pi D). Pembaca dikenalkan pada kosakata pokoknya — contoh program bubut CNC sederhana — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh program bubut CNC sederhana bertumpu pada pakem kelompok ini: G90 absolut; G91 inkremental. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh program bubut CNC sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini diambil kasus yang memuat contoh program bubut CNC sederhana, lalu contoh program bubut CNC sederhana dikerjakan mengikuti pakem G96 kecepatan potong konstan; G97 putaran konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh program bubut CNC sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh program bubut CNC sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana". Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini dengan pakem kekasaran permukaan memburuk dengan feed besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui mekanisme contoh program bubut CNC sederhana langkah demi langkah; Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana; Salah tafsir yang lazim mengenai contoh program bubut CNC sederhana; Pertanyaan terbuka terkait contoh program bubut CNC sederhana. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme contoh program bubut CNC sederhana langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh program bubut CNC sederhana — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme contoh program bubut CNC sederhana langkah demi langkah dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh program bubut CNC sederhana dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G90 absolut; G91 inkremental. Unsur istilah yang menyusunnya (contoh program bubut CNC sederhana) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh program bubut CNC sederhana bertumpu pada pakem kelompok ini: G96 kecepatan potong konstan; G97 putaran konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh program bubut CNC sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana diambil kasus yang memuat contoh program bubut CNC sederhana, lalu contoh program bubut CNC sederhana dikerjakan mengikuti pakem M03/M04/M05 mengatur arah dan henti spindel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh program bubut CNC sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh program bubut CNC sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh program bubut CNC sederhana meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana dengan pakem kekasaran permukaan memburuk dengan feed besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh program bubut CNC sederhana, kekeliruan khas pembaca adalah tertukar antara contoh program bubut CNC sederhana dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh program bubut CNC sederhana dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh program bubut CNC sederhana pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh program bubut CNC sederhana dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — umur pahat Taylor: V T^n = C. Unsur istilah yang menyusunnya (contoh program bubut CNC sederhana) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh program bubut CNC sederhana bertumpu pada pakem kelompok ini: laju penghasilan geram menentukan waktu pemesinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh program bubut CNC sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana diambil kasus yang memuat contoh program bubut CNC sederhana, lalu contoh program bubut CNC sederhana dikerjakan mengikuti pakem G90 absolut; G91 inkremental sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh program bubut CNC sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh program bubut CNC sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme contoh program bubut CNC sederhana langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme contoh program bubut CNC sederhana langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai contoh program bubut CNC sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana dengan pakem M03/M04/M05 mengatur arah dan henti spindel; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Pada akhir subbab, pembaca sanggup membedakan contoh program bubut CNC sederhana dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai contoh program bubut CNC sederhana dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; kerangka kerja terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh program bubut CNC sederhana, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G90 absolut; G91 inkremental. Pembaca dikenalkan pada kosakata pokoknya — contoh program bubut CNC sederhana — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: umur pahat Taylor: V T^n = C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh program bubut CNC sederhana.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh program bubut CNC sederhana, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana yang memuat contoh program bubut CNC sederhana: diketahui dan ditanyakan ditulis lebih dulu, pakem G96 kecepatan potong konstan; G97 putaran konstan diterapkan pada contoh program bubut CNC sederhana baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh program bubut CNC sederhana diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh program bubut CNC sederhana, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana") dan subbab berikutnya ("Pertanyaan terbuka terkait contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait contoh program bubut CNC sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem M03/M04/M05 mengatur arah dan henti spindel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh program bubut CNC sederhana ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (umur pahat Taylor: V T^n = C); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh program bubut CNC sederhana tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait contoh program bubut CNC sederhana dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh program bubut CNC sederhana sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: G96 kecepatan potong konstan; G97 putaran konstan. Istilah penyusunnya — contoh program bubut CNC sederhana — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh program bubut CNC sederhana diringkas oleh pakem kelompok berikut: kekasaran permukaan memburuk dengan feed besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh program bubut CNC sederhana pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh program bubut CNC sederhana dari awal sampai akhir: rumusan soal, penerapan pakem umur pahat Taylor: V T^n = C pada contoh program bubut CNC sederhana, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh program bubut CNC sederhana yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh program bubut CNC sederhana dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai contoh program bubut CNC sederhana") dan subbab berikutnya ("Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai contoh program bubut CNC sederhana" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem laju penghasilan geram menentukan waktu pemesinan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh program bubut CNC sederhana sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh program bubut CNC sederhana dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang contoh program bubut CNC sederhana dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh program bubut CNC sederhana, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G96 kecepatan potong konstan; G97 putaran konstan. Pembaca dikenalkan pada kosakata pokoknya — contoh program bubut CNC sederhana — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: putaran spindel n = 1000 Cs / (pi D). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh program bubut CNC sederhana.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh program bubut CNC sederhana, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana yang memuat contoh program bubut CNC sederhana: diketahui dan ditanyakan ditulis lebih dulu, pakem kekasaran permukaan memburuk dengan feed besar diterapkan pada contoh program bubut CNC sederhana baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh program bubut CNC sederhana diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh program bubut CNC sederhana, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait contoh program bubut CNC sederhana") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait contoh program bubut CNC sederhana" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam contoh program bubut CNC sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem M03/M04/M05 mengatur arah dan henti spindel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh program bubut CNC sederhana — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam contoh program bubut CNC sederhana dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh program bubut CNC sederhana dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G96 kecepatan potong konstan; G97 putaran konstan. Istilah penyusunnya — contoh program bubut CNC sederhana — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh program bubut CNC sederhana bertumpu pada pakem kelompok ini: G90 absolut; G91 inkremental. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh program bubut CNC sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana diambil kasus yang memuat contoh program bubut CNC sederhana, lalu contoh program bubut CNC sederhana dikerjakan mengikuti pakem M03/M04/M05 mengatur arah dan henti spindel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh program bubut CNC sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh program bubut CNC sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana untuk dipakai pada bab berikutnya, "Bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08". Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana dengan pakem laju penghasilan geram menentukan waktu pemesinan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini; Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah; Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata; Batas keabsahan dan kegagalan model g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 secara tepat dalam rangkaian bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil g-code (G00 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian g-code (G00 dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G90 absolut; G91 inkremental. Istilah penyusunnya — g-code (G00; g02/03; g54–59) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 bertumpu pada pakem kelompok ini: kekasaran permukaan memburuk dengan feed besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 diambil kasus yang memuat g-code (G00, lalu g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dikerjakan mengikuti pakem umur pahat Taylor: V T^n = C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data g-code (G00 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab berikutnya ("Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ke depan, hasilnya diteruskan ke "Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan pakem G96 kecepatan potong konstan; G97 putaran konstan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 secara tepat dalam rangkaian bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok g-code (G00 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme g-code (G00 dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Istilah penyusunnya — g-code (G00; g02/03; g54–59) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 diringkas oleh pakem kelompok berikut: kekasaran permukaan memburuk dengan feed besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus g-code (G00 dari awal sampai akhir: rumusan soal, penerapan pakem G96 kecepatan potong konstan; G97 putaran konstan pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data g-code (G00 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem umur pahat Taylor: V T^n = C; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kekasaran permukaan memburuk dengan feed besar, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 secara tepat dalam rangkaian bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai g-code (G00 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan g-code (G00 dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G90 absolut; G91 inkremental. Istilah penyusunnya — g-code (G00; g02/03; g54–59) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 bertumpu pada pakem kelompok ini: G96 kecepatan potong konstan; G97 putaran konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 diambil kasus yang memuat g-code (G00, lalu g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dikerjakan mengikuti pakem kekasaran permukaan memburuk dengan feed besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data g-code (G00 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan pakem putaran spindel n = 1000 Cs / (pi D); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, kekeliruan khas pembaca adalah tertukar antara g-code (G00 dan g02/03, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 secara tepat dalam rangkaian bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai g-code (G00 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok kegagalan model g-code (G00 pada subbab ini</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: G96 kecepatan potong konstan; G97 putaran konstan. Istilah penyusunnya — g-code (G00; g02/03; g54–59) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 diringkas oleh pakem kelompok berikut: kekasaran permukaan memburuk dengan feed besar. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus g-code (G00 dari awal sampai akhir: rumusan soal, penerapan pakem umur pahat Taylor: V T^n = C pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data g-code (G00 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem putaran spindel n = 1000 Cs / (pi D); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 secara tepat dalam rangkaian bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok g-code (G00 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait g-code (G00 dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Pembaca dikenalkan pada kosakata pokoknya — g-code (G00; g02/03; g54–59) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 diringkas oleh pakem kelompok berikut: umur pahat Taylor: V T^n = C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus g-code (G00 dari awal sampai akhir: rumusan soal, penerapan pakem G96 kecepatan potong konstan; G97 putaran konstan pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data g-code (G00 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") dan subbab berikutnya ("Sejarah singkat pemahaman tentang g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08" sebagai bekal masuk; tanpa bekal itu, g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem G90 absolut; G91 inkremental; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 secara tepat dalam rangkaian bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok g-code (G00 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang g-code (G00 dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G96 kecepatan potong konstan; G97 putaran konstan. Pembaca dikenalkan pada kosakata pokoknya — g-code (G00; g02/03; g54–59) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G90 absolut; G91 inkremental. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 yang memuat g-code (G00: diketahui dan ditanyakan ditulis lebih dulu, pakem M03/M04/M05 mengatur arah dan henti spindel diterapkan pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada g-code (G00 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08" sebagai bekal masuk; tanpa bekal itu, g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem umur pahat Taylor: V T^n = C dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 secara tepat dalam rangkaian bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Pada akhir subbab, pembaca sanggup membedakan g-code (G00 dari g02/03 dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan g-code (G00 dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G96 kecepatan potong konstan; G97 putaran konstan. Unsur istilah yang menyusunnya (g-code (G00; g02/03; g54–59)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 bertumpu pada pakem kelompok ini: M03/M04/M05 mengatur arah dan henti spindel. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 diambil kasus yang memuat g-code (G00, lalu g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dikerjakan mengikuti pakem umur pahat Taylor: V T^n = C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data g-code (G00 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08" sebagai bekal masuk; tanpa bekal itu, g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada offset kerja dan tool offset". Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan pakem kekasaran permukaan memburuk dengan feed besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, kekeliruan khas pembaca adalah tertukar antara g-code (G00 dan g02/03, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada offset kerja dan tool offset</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini; Mekanisme offset kerja dan tool offset langkah demi langkah; Bukti, data, dan contoh pendukung offset kerja dan tool offset; Penerapan offset kerja dan tool offset pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada offset kerja dan tool offset sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian besaran dan hubungan kunci pada offset kerja dan tool offset. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok offset kerja tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian offset kerja dalam besaran dan hubungan kunci pada offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah offset kerja dan tool offset, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: putaran spindel n = 1000 Cs / (pi D). Pembaca dikenalkan pada kosakata pokoknya — offset kerja; tool offset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada offset kerja dan tool offset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G90 absolut; G91 inkremental. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks offset kerja dan tool offset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada offset kerja dan tool offset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada offset kerja dan tool offset yang memuat offset kerja: diketahui dan ditanyakan ditulis lebih dulu, pakem G96 kecepatan potong konstan; G97 putaran konstan diterapkan pada offset kerja dan tool offset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada offset kerja diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada offset kerja dan tool offset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Ruang subbab berikutnya ("Mekanisme offset kerja dan tool offset langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, offset kerja dan tool offset meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada offset kerja dan tool offset. Ke depan, hasilnya diteruskan ke "Mekanisme offset kerja dan tool offset langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem kekasaran permukaan memburuk dengan feed besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme offset kerja dan tool offset langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian besaran dan hubungan kunci pada offset kerja dan tool offset. Pada akhir subbab, pembaca sanggup membedakan offset kerja dari tool offset dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada offset kerja dan tool offset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme offset kerja dalam besaran dan hubungan kunci pada offset kerja dan tool offset</li>
    <li>Pokok tool offset langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah offset kerja dan tool offset, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Istilah penyusunnya — offset kerja; tool offset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: umur pahat Taylor: V T^n = C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks offset kerja dan tool offset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada offset kerja dan tool offset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada offset kerja dan tool offset yang memuat offset kerja: diketahui dan ditanyakan ditulis lebih dulu, pakem G90 absolut; G91 inkremental diterapkan pada offset kerja dan tool offset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada offset kerja diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada offset kerja dan tool offset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Ruang subbab sebelumnya ("Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem putaran spindel n = 1000 Cs / (pi D) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada offset kerja dan tool offset ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (umur pahat Taylor: V T^n = C); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian besaran dan hubungan kunci pada offset kerja dan tool offset. Pada akhir subbab, pembaca sanggup membedakan offset kerja dari tool offset dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada offset kerja dan tool offset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada offset kerja dan tool offset</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung offset kerja pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: offset kerja dan tool offset dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — umur pahat Taylor: V T^n = C. Unsur istilah yang menyusunnya (offset kerja; tool offset) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada offset kerja dan tool offset umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada offset kerja dan tool offset bertumpu pada pakem kelompok ini: G96 kecepatan potong konstan; G97 putaran konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal offset kerja dan tool offset dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada offset kerja dan tool offset diambil kasus yang memuat offset kerja, lalu offset kerja dan tool offset dikerjakan mengikuti pakem laju penghasilan geram menentukan waktu pemesinan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data offset kerja dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga offset kerja dan tool offset harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Ruang subbab sebelumnya ("Mekanisme offset kerja dan tool offset langkah demi langkah") dan subbab berikutnya ("Penerapan offset kerja dan tool offset pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme offset kerja dan tool offset langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan offset kerja dan tool offset pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada offset kerja dan tool offset dengan pakem G90 absolut; G91 inkremental; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan offset kerja dan tool offset pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian besaran dan hubungan kunci pada offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan offset kerja dalam besaran dan hubungan kunci pada offset kerja dan tool offset</li>
    <li>Pokok tool offset pada kasus nyata pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti offset kerja dan tool offset sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: G90 absolut; G91 inkremental. Istilah penyusunnya — offset kerja; tool offset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur offset kerja dan tool offset diringkas oleh pakem kelompok berikut: umur pahat Taylor: V T^n = C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi offset kerja dan tool offset pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus offset kerja dari awal sampai akhir: rumusan soal, penerapan pakem putaran spindel n = 1000 Cs / (pi D) pada offset kerja dan tool offset, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data offset kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang offset kerja dan tool offset dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung offset kerja dan tool offset") dan subbab berikutnya ("Pertanyaan terbuka terkait offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem G96 kecepatan potong konstan; G97 putaran konstan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil offset kerja dan tool offset sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada offset kerja dan tool offset rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem umur pahat Taylor: V T^n = C, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian besaran dan hubungan kunci pada offset kerja dan tool offset. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil offset kerja dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait offset kerja dalam besaran dan hubungan kunci pada offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah offset kerja dan tool offset, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: umur pahat Taylor: V T^n = C. Istilah penyusunnya — offset kerja; tool offset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: laju penghasilan geram menentukan waktu pemesinan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks offset kerja dan tool offset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada offset kerja dan tool offset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada offset kerja dan tool offset yang memuat offset kerja: diketahui dan ditanyakan ditulis lebih dulu, pakem kekasaran permukaan memburuk dengan feed besar diterapkan pada offset kerja dan tool offset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada offset kerja diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada offset kerja dan tool offset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Ruang subbab sebelumnya ("Penerapan offset kerja dan tool offset pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan offset kerja dan tool offset pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem putaran spindel n = 1000 Cs / (pi D) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian besaran dan hubungan kunci pada offset kerja dan tool offset. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok offset kerja tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai offset kerja dalam besaran dan hubungan kunci pada offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti offset kerja dan tool offset sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: laju penghasilan geram menentukan waktu pemesinan. Pembaca dikenalkan pada kosakata pokoknya — offset kerja; tool offset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada offset kerja dan tool offset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur offset kerja dan tool offset diringkas oleh pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi offset kerja dan tool offset pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus offset kerja dari awal sampai akhir: rumusan soal, penerapan pakem kekasaran permukaan memburuk dengan feed besar pada offset kerja dan tool offset, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data offset kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang offset kerja dan tool offset dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada offset kerja dan tool offset untuk dipakai pada bab berikutnya, "Model teoretis untuk offset kerja dan tool offset". Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem umur pahat Taylor: V T^n = C; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil offset kerja dan tool offset sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Model teoretis untuk offset kerja dan tool offset</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar offset kerja dan tool offset; Bukti, data, dan contoh pendukung offset kerja dan tool offset; Batas keabsahan dan kegagalan model offset kerja dan tool offset. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk offset kerja dan tool offset sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian model teoretis untuk offset kerja dan tool offset. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok offset kerja tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian offset kerja dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: offset kerja dan tool offset dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G90 absolut; G91 inkremental. Istilah penyusunnya — offset kerja; tool offset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk offset kerja dan tool offset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada offset kerja dan tool offset bertumpu pada pakem kelompok ini: umur pahat Taylor: V T^n = C. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal offset kerja dan tool offset dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk offset kerja dan tool offset diambil kasus yang memuat offset kerja, lalu offset kerja dan tool offset dikerjakan mengikuti pakem kekasaran permukaan memburuk dengan feed besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data offset kerja dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga offset kerja dan tool offset harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk offset kerja dan tool offset. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, offset kerja dan tool offset meletakkan bekal bagi seluruh rangkaian model teoretis untuk offset kerja dan tool offset. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan model teoretis untuk offset kerja dan tool offset dengan pakem laju penghasilan geram menentukan waktu pemesinan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian model teoretis untuk offset kerja dan tool offset. Pada akhir subbab, pembaca sanggup membedakan offset kerja dari tool offset dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk offset kerja dan tool offset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok hubungan dasar offset kerja pada subbab ini</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah offset kerja dan tool offset, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G96 kecepatan potong konstan; G97 putaran konstan. Pembaca dikenalkan pada kosakata pokoknya — offset kerja; tool offset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk offset kerja dan tool offset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G90 absolut; G91 inkremental. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks offset kerja dan tool offset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada offset kerja dan tool offset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk offset kerja dan tool offset yang memuat offset kerja: diketahui dan ditanyakan ditulis lebih dulu, pakem M03/M04/M05 mengatur arah dan henti spindel diterapkan pada offset kerja dan tool offset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada offset kerja diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada offset kerja dan tool offset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem putaran spindel n = 1000 Cs / (pi D) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada offset kerja dan tool offset ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (G90 absolut; G91 inkremental); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian model teoretis untuk offset kerja dan tool offset. Pada akhir subbab, pembaca sanggup membedakan offset kerja dari tool offset dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk offset kerja dan tool offset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung offset kerja pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah offset kerja dan tool offset, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: laju penghasilan geram menentukan waktu pemesinan. Istilah penyusunnya — offset kerja; tool offset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk offset kerja dan tool offset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: umur pahat Taylor: V T^n = C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks offset kerja dan tool offset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada offset kerja dan tool offset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk offset kerja dan tool offset yang memuat offset kerja: diketahui dan ditanyakan ditulis lebih dulu, pakem G90 absolut; G91 inkremental diterapkan pada offset kerja dan tool offset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada offset kerja diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada offset kerja dan tool offset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk offset kerja dan tool offset. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar offset kerja dan tool offset") dan subbab berikutnya ("Batas keabsahan dan kegagalan model offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem M03/M04/M05 mengatur arah dan henti spindel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian model teoretis untuk offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok kegagalan model offset kerja pada subbab ini</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: offset kerja dan tool offset dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — kekasaran permukaan memburuk dengan feed besar. Unsur istilah yang menyusunnya (offset kerja; tool offset) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk offset kerja dan tool offset umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada offset kerja dan tool offset bertumpu pada pakem kelompok ini: laju penghasilan geram menentukan waktu pemesinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal offset kerja dan tool offset dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk offset kerja dan tool offset diambil kasus yang memuat offset kerja, lalu offset kerja dan tool offset dikerjakan mengikuti pakem G96 kecepatan potong konstan; G97 putaran konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data offset kerja dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga offset kerja dan tool offset harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung offset kerja dan tool offset") dan subbab berikutnya ("Salah tafsir yang lazim mengenai offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan model teoretis untuk offset kerja dan tool offset dengan pakem putaran spindel n = 1000 Cs / (pi D); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian model teoretis untuk offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai offset kerja dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah offset kerja dan tool offset, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: laju penghasilan geram menentukan waktu pemesinan. Unsur istilah yang menyusunnya (offset kerja; tool offset) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk offset kerja dan tool offset umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks offset kerja dan tool offset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada offset kerja dan tool offset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk offset kerja dan tool offset yang memuat offset kerja: diketahui dan ditanyakan ditulis lebih dulu, pakem kekasaran permukaan memburuk dengan feed besar diterapkan pada offset kerja dan tool offset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada offset kerja diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada offset kerja dan tool offset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model offset kerja dan tool offset") dan subbab berikutnya ("Pertanyaan terbuka terkait offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem G90 absolut; G91 inkremental dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada offset kerja dan tool offset ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (G96 kecepatan potong konstan; G97 putaran konstan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian model teoretis untuk offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait offset kerja dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: offset kerja dan tool offset dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — M03/M04/M05 mengatur arah dan henti spindel. Istilah penyusunnya — offset kerja; tool offset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk offset kerja dan tool offset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada offset kerja dan tool offset bertumpu pada pakem kelompok ini: G96 kecepatan potong konstan; G97 putaran konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal offset kerja dan tool offset dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk offset kerja dan tool offset diambil kasus yang memuat offset kerja, lalu offset kerja dan tool offset dikerjakan mengikuti pakem putaran spindel n = 1000 Cs / (pi D) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data offset kerja dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga offset kerja dan tool offset harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk offset kerja dan tool offset. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai offset kerja dan tool offset") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan model teoretis untuk offset kerja dan tool offset dengan pakem umur pahat Taylor: V T^n = C; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian model teoretis untuk offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan offset kerja dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti offset kerja dan tool offset sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: G90 absolut; G91 inkremental. Pembaca dikenalkan pada kosakata pokoknya — offset kerja; tool offset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk offset kerja dan tool offset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur offset kerja dan tool offset diringkas oleh pakem kelompok berikut: laju penghasilan geram menentukan waktu pemesinan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi offset kerja dan tool offset pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus offset kerja dari awal sampai akhir: rumusan soal, penerapan pakem putaran spindel n = 1000 Cs / (pi D) pada offset kerja dan tool offset, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data offset kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang offset kerja dan tool offset dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk offset kerja dan tool offset untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang contoh program bubut CNC sederhana". Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem kekasaran permukaan memburuk dengan feed besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil offset kerja dan tool offset sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada offset kerja dan tool offset rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk offset kerja dan tool offset. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem laju penghasilan geram menentukan waktu pemesinan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Salah tafsir yang lazim tentang contoh program bubut CNC sederhana</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui mekanisme contoh program bubut CNC sederhana langkah demi langkah; Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana; Penerapan contoh program bubut CNC sederhana pada kasus nyata; Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang contoh program bubut CNC sederhana sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme contoh program bubut CNC sederhana langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh program bubut CNC sederhana tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme contoh program bubut CNC sederhana langkah demi langkah dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh program bubut CNC sederhana dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — M03/M04/M05 mengatur arah dan henti spindel. Pembaca dikenalkan pada kosakata pokoknya — contoh program bubut CNC sederhana — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang contoh program bubut CNC sederhana, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh program bubut CNC sederhana bertumpu pada pakem kelompok ini: kekasaran permukaan memburuk dengan feed besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh program bubut CNC sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang contoh program bubut CNC sederhana diambil kasus yang memuat contoh program bubut CNC sederhana, lalu contoh program bubut CNC sederhana dikerjakan mengikuti pakem G96 kecepatan potong konstan; G97 putaran konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh program bubut CNC sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh program bubut CNC sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh program bubut CNC sederhana meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang contoh program bubut CNC sederhana dengan pakem putaran spindel n = 1000 Cs / (pi D); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh program bubut CNC sederhana, kekeliruan khas pembaca adalah tertukar antara contoh program bubut CNC sederhana dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh program bubut CNC sederhana tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh program bubut CNC sederhana pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; kerangka kerja terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh program bubut CNC sederhana, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G90 absolut; G91 inkremental. Istilah penyusunnya — contoh program bubut CNC sederhana — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: M03/M04/M05 mengatur arah dan henti spindel. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh program bubut CNC sederhana.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh program bubut CNC sederhana, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang contoh program bubut CNC sederhana yang memuat contoh program bubut CNC sederhana: diketahui dan ditanyakan ditulis lebih dulu, pakem kekasaran permukaan memburuk dengan feed besar diterapkan pada contoh program bubut CNC sederhana baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh program bubut CNC sederhana diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh program bubut CNC sederhana, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Ruang subbab sebelumnya ("Mekanisme contoh program bubut CNC sederhana langkah demi langkah") dan subbab berikutnya ("Penerapan contoh program bubut CNC sederhana pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme contoh program bubut CNC sederhana langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan contoh program bubut CNC sederhana pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem putaran spindel n = 1000 Cs / (pi D) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan contoh program bubut CNC sederhana pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh program bubut CNC sederhana tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan contoh program bubut CNC sederhana pada kasus nyata dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh program bubut CNC sederhana sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: putaran spindel n = 1000 Cs / (pi D). Unsur istilah yang menyusunnya (contoh program bubut CNC sederhana) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang contoh program bubut CNC sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh program bubut CNC sederhana diringkas oleh pakem kelompok berikut: laju penghasilan geram menentukan waktu pemesinan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh program bubut CNC sederhana pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh program bubut CNC sederhana dari awal sampai akhir: rumusan soal, penerapan pakem G96 kecepatan potong konstan; G97 putaran konstan pada contoh program bubut CNC sederhana, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh program bubut CNC sederhana yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh program bubut CNC sederhana dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana") dan subbab berikutnya ("Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem umur pahat Taylor: V T^n = C; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh program bubut CNC sederhana sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh program bubut CNC sederhana rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem laju penghasilan geram menentukan waktu pemesinan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh program bubut CNC sederhana — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana</li>
    <li>Pokok kegagalan model contoh program bubut CNC sederhana pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh program bubut CNC sederhana, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Istilah penyusunnya — contoh program bubut CNC sederhana — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh program bubut CNC sederhana.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh program bubut CNC sederhana, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang contoh program bubut CNC sederhana yang memuat contoh program bubut CNC sederhana: diketahui dan ditanyakan ditulis lebih dulu, pakem umur pahat Taylor: V T^n = C diterapkan pada contoh program bubut CNC sederhana baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh program bubut CNC sederhana diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh program bubut CNC sederhana, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Ruang subbab sebelumnya ("Penerapan contoh program bubut CNC sederhana pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan contoh program bubut CNC sederhana pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem putaran spindel n = 1000 Cs / (pi D) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh program bubut CNC sederhana tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang contoh program bubut CNC sederhana dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh program bubut CNC sederhana dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — putaran spindel n = 1000 Cs / (pi D). Unsur istilah yang menyusunnya (contoh program bubut CNC sederhana) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang contoh program bubut CNC sederhana umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh program bubut CNC sederhana bertumpu pada pakem kelompok ini: G90 absolut; G91 inkremental. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh program bubut CNC sederhana dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang contoh program bubut CNC sederhana diambil kasus yang memuat contoh program bubut CNC sederhana, lalu contoh program bubut CNC sederhana dikerjakan mengikuti pakem G96 kecepatan potong konstan; G97 putaran konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh program bubut CNC sederhana dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh program bubut CNC sederhana harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang contoh program bubut CNC sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana") dan subbab berikutnya ("Sintesis sementara mengenai contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai contoh program bubut CNC sederhana", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang contoh program bubut CNC sederhana dengan pakem umur pahat Taylor: V T^n = C; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh program bubut CNC sederhana secara tepat dalam rangkaian salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh program bubut CNC sederhana dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai contoh program bubut CNC sederhana dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh program bubut CNC sederhana sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: G90 absolut; G91 inkremental. Pembaca dikenalkan pada kosakata pokoknya — contoh program bubut CNC sederhana — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang contoh program bubut CNC sederhana, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh program bubut CNC sederhana diringkas oleh pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh program bubut CNC sederhana pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh program bubut CNC sederhana dari awal sampai akhir: rumusan soal, penerapan pakem M03/M04/M05 mengatur arah dan henti spindel pada contoh program bubut CNC sederhana, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh program bubut CNC sederhana yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh program bubut CNC sederhana dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana" sebagai bekal masuk; tanpa bekal itu, contoh program bubut CNC sederhana kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang contoh program bubut CNC sederhana untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan offset kerja dan tool offset". Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem putaran spindel n = 1000 Cs / (pi D); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh program bubut CNC sederhana sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh penerapan gagasan offset kerja dan tool offset</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini; Mekanisme offset kerja dan tool offset langkah demi langkah; Batas keabsahan dan kegagalan model offset kerja dan tool offset; Pertanyaan terbuka terkait offset kerja dan tool offset. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan offset kerja dan tool offset sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian contoh penerapan gagasan offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian offset kerja dalam contoh penerapan gagasan offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: offset kerja dan tool offset dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G90 absolut; G91 inkremental. Pembaca dikenalkan pada kosakata pokoknya — offset kerja; tool offset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan offset kerja dan tool offset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada offset kerja dan tool offset bertumpu pada pakem kelompok ini: laju penghasilan geram menentukan waktu pemesinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal offset kerja dan tool offset dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan offset kerja dan tool offset diambil kasus yang memuat offset kerja, lalu offset kerja dan tool offset dikerjakan mengikuti pakem umur pahat Taylor: V T^n = C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data offset kerja dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga offset kerja dan tool offset harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan offset kerja dan tool offset. Ruang subbab berikutnya ("Mekanisme offset kerja dan tool offset langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, offset kerja dan tool offset meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan offset kerja dan tool offset. Ke depan, hasilnya diteruskan ke "Mekanisme offset kerja dan tool offset langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan offset kerja dan tool offset dengan pakem G96 kecepatan potong konstan; G97 putaran konstan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme offset kerja dan tool offset langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian contoh penerapan gagasan offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme offset kerja dalam contoh penerapan gagasan offset kerja dan tool offset</li>
    <li>Pokok tool offset langkah demi langkah pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah offset kerja dan tool offset, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Istilah penyusunnya — offset kerja; tool offset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan offset kerja dan tool offset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: laju penghasilan geram menentukan waktu pemesinan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks offset kerja dan tool offset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada offset kerja dan tool offset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan offset kerja dan tool offset yang memuat offset kerja: diketahui dan ditanyakan ditulis lebih dulu, pakem G90 absolut; G91 inkremental diterapkan pada offset kerja dan tool offset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada offset kerja diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada offset kerja dan tool offset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem putaran spindel n = 1000 Cs / (pi D) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada offset kerja dan tool offset ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (laju penghasilan geram menentukan waktu pemesinan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian contoh penerapan gagasan offset kerja dan tool offset. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok offset kerja tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan offset kerja dan tool offset</li>
    <li>Pokok kegagalan model offset kerja pada subbab ini</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: offset kerja dan tool offset dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — kekasaran permukaan memburuk dengan feed besar. Pembaca dikenalkan pada kosakata pokoknya — offset kerja; tool offset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan offset kerja dan tool offset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada offset kerja dan tool offset bertumpu pada pakem kelompok ini: putaran spindel n = 1000 Cs / (pi D). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal offset kerja dan tool offset dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan offset kerja dan tool offset diambil kasus yang memuat offset kerja, lalu offset kerja dan tool offset dikerjakan mengikuti pakem G96 kecepatan potong konstan; G97 putaran konstan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data offset kerja dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga offset kerja dan tool offset harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme offset kerja dan tool offset langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme offset kerja dan tool offset langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan offset kerja dan tool offset dengan pakem M03/M04/M05 mengatur arah dan henti spindel; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian contoh penerapan gagasan offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait offset kerja dalam contoh penerapan gagasan offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti offset kerja dan tool offset sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: kekasaran permukaan memburuk dengan feed besar. Pembaca dikenalkan pada kosakata pokoknya — offset kerja; tool offset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan offset kerja dan tool offset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur offset kerja dan tool offset diringkas oleh pakem kelompok berikut: putaran spindel n = 1000 Cs / (pi D). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi offset kerja dan tool offset pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus offset kerja dari awal sampai akhir: rumusan soal, penerapan pakem laju penghasilan geram menentukan waktu pemesinan pada offset kerja dan tool offset, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data offset kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang offset kerja dan tool offset dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model offset kerja dan tool offset") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem umur pahat Taylor: V T^n = C; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil offset kerja dan tool offset sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian contoh penerapan gagasan offset kerja dan tool offset. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok offset kerja tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam offset kerja dalam contoh penerapan gagasan offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti offset kerja dan tool offset sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: laju penghasilan geram menentukan waktu pemesinan. Unsur istilah yang menyusunnya (offset kerja; tool offset) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan offset kerja dan tool offset umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur offset kerja dan tool offset diringkas oleh pakem kelompok berikut: umur pahat Taylor: V T^n = C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi offset kerja dan tool offset pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus offset kerja dari awal sampai akhir: rumusan soal, penerapan pakem putaran spindel n = 1000 Cs / (pi D) pada offset kerja dan tool offset, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data offset kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang offset kerja dan tool offset dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan offset kerja dan tool offset. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait offset kerja dan tool offset") dan subbab berikutnya ("Sintesis sementara mengenai offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem G96 kecepatan potong konstan; G97 putaran konstan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil offset kerja dan tool offset sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian contoh penerapan gagasan offset kerja dan tool offset. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok offset kerja tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai offset kerja dalam contoh penerapan gagasan offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti offset kerja dan tool offset sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Unsur istilah yang menyusunnya (offset kerja; tool offset) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan offset kerja dan tool offset umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur offset kerja dan tool offset diringkas oleh pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi offset kerja dan tool offset pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus offset kerja dari awal sampai akhir: rumusan soal, penerapan pakem G90 absolut; G91 inkremental pada offset kerja dan tool offset, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data offset kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang offset kerja dan tool offset dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan offset kerja dan tool offset untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik". Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem putaran spindel n = 1000 Cs / (pi D); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil offset kerja dan tool offset sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik; Penerapan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada kasus nyata; Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Pada akhir subbab, pembaca sanggup membedakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G96 kecepatan potong konstan; G97 putaran konstan. Unsur istilah yang menyusunnya (perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G90 absolut; G91 inkremental. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik: diketahui dan ditanyakan ditulis lebih dulu, pakem umur pahat Taylor: V T^n = C diterapkan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem M03/M04/M05 mengatur arah dan henti spindel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — umur pahat Taylor: V T^n = C. Istilah penyusunnya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik bertumpu pada pakem kelompok ini: laju penghasilan geram menentukan waktu pemesinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diambil kasus yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dikerjakan mengikuti pakem putaran spindel n = 1000 Cs / (pi D) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan pakem kekasaran permukaan memburuk dengan feed besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, kekeliruan khas pembaca adalah tertukar antara perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Pada akhir subbab, pembaca sanggup membedakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada kasus nyata dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G96 kecepatan potong konstan; G97 putaran konstan. Istilah penyusunnya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G90 absolut; G91 inkremental. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik: diketahui dan ditanyakan ditulis lebih dulu, pakem kekasaran permukaan memburuk dengan feed besar diterapkan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem laju penghasilan geram menentukan waktu pemesinan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (G90 absolut; G91 inkremental); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Pada akhir subbab, pembaca sanggup membedakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — umur pahat Taylor: V T^n = C. Istilah penyusunnya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik bertumpu pada pakem kelompok ini: kekasaran permukaan memburuk dengan feed besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diambil kasus yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dikerjakan mengikuti pakem G90 absolut; G91 inkremental sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Penerapan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan pakem G96 kecepatan potong konstan; G97 putaran konstan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: kekasaran permukaan memburuk dengan feed besar. Pembaca dikenalkan pada kosakata pokoknya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G90 absolut; G91 inkremental. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik: diketahui dan ditanyakan ditulis lebih dulu, pakem putaran spindel n = 1000 Cs / (pi D) diterapkan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem G96 kecepatan potong konstan; G97 putaran konstan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — putaran spindel n = 1000 Cs / (pi D). Unsur istilah yang menyusunnya (perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik bertumpu pada pakem kelompok ini: umur pahat Taylor: V T^n = C. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diambil kasus yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dikerjakan mengikuti pakem kekasaran permukaan memburuk dengan feed besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan pakem G90 absolut; G91 inkremental; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, kekeliruan khas pembaca adalah tertukar antara perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: G90 absolut; G91 inkremental. Unsur istilah yang menyusunnya (perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diringkas oleh pakem kelompok berikut: umur pahat Taylor: V T^n = C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari awal sampai akhir: rumusan soal, penerapan pakem kekasaran permukaan memburuk dengan feed besar pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar offset kerja dan tool offset". Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem G96 kecepatan potong konstan; G97 putaran konstan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pertanyaan terbuka seputar offset kerja dan tool offset</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar offset kerja dan tool offset; Penerapan offset kerja dan tool offset pada kasus nyata; Batas keabsahan dan kegagalan model offset kerja dan tool offset. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar offset kerja dan tool offset sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian pertanyaan terbuka seputar offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian offset kerja dalam pertanyaan terbuka seputar offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: offset kerja dan tool offset dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G96 kecepatan potong konstan; G97 putaran konstan. Unsur istilah yang menyusunnya (offset kerja; tool offset) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar offset kerja dan tool offset umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada offset kerja dan tool offset bertumpu pada pakem kelompok ini: G90 absolut; G91 inkremental. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal offset kerja dan tool offset dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar offset kerja dan tool offset diambil kasus yang memuat offset kerja, lalu offset kerja dan tool offset dikerjakan mengikuti pakem M03/M04/M05 mengatur arah dan henti spindel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data offset kerja dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga offset kerja dan tool offset harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar offset kerja dan tool offset. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, offset kerja dan tool offset meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar offset kerja dan tool offset. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar offset kerja dan tool offset dengan pakem kekasaran permukaan memburuk dengan feed besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian pertanyaan terbuka seputar offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar offset kerja dan tool offset</li>
    <li>Pokok hubungan dasar offset kerja pada subbab ini</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah offset kerja dan tool offset, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: umur pahat Taylor: V T^n = C. Istilah penyusunnya — offset kerja; tool offset — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar offset kerja dan tool offset. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: putaran spindel n = 1000 Cs / (pi D). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks offset kerja dan tool offset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada offset kerja dan tool offset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar offset kerja dan tool offset yang memuat offset kerja: diketahui dan ditanyakan ditulis lebih dulu, pakem G96 kecepatan potong konstan; G97 putaran konstan diterapkan pada offset kerja dan tool offset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada offset kerja diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada offset kerja dan tool offset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan offset kerja dan tool offset pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan offset kerja dan tool offset pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem laju penghasilan geram menentukan waktu pemesinan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada offset kerja dan tool offset ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (putaran spindel n = 1000 Cs / (pi D)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan offset kerja dan tool offset pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian pertanyaan terbuka seputar offset kerja dan tool offset. Pada akhir subbab, pembaca sanggup membedakan offset kerja dari tool offset dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar offset kerja dan tool offset.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan offset kerja dalam pertanyaan terbuka seputar offset kerja dan tool offset</li>
    <li>Pokok tool offset pada kasus nyata pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah offset kerja dan tool offset, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G90 absolut; G91 inkremental. Unsur istilah yang menyusunnya (offset kerja; tool offset) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar offset kerja dan tool offset umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks offset kerja dan tool offset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada offset kerja dan tool offset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar offset kerja dan tool offset yang memuat offset kerja: diketahui dan ditanyakan ditulis lebih dulu, pakem M03/M04/M05 mengatur arah dan henti spindel diterapkan pada offset kerja dan tool offset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada offset kerja diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada offset kerja dan tool offset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar offset kerja dan tool offset. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar offset kerja dan tool offset") dan subbab berikutnya ("Batas keabsahan dan kegagalan model offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem umur pahat Taylor: V T^n = C dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada offset kerja dan tool offset ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (G96 kecepatan potong konstan; G97 putaran konstan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian pertanyaan terbuka seputar offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar offset kerja dan tool offset</li>
    <li>Pokok kegagalan model offset kerja pada subbab ini</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah offset kerja dan tool offset, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: kekasaran permukaan memburuk dengan feed besar. Unsur istilah yang menyusunnya (offset kerja; tool offset) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar offset kerja dan tool offset umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G90 absolut; G91 inkremental. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks offset kerja dan tool offset.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada offset kerja dan tool offset, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar offset kerja dan tool offset yang memuat offset kerja: diketahui dan ditanyakan ditulis lebih dulu, pakem G96 kecepatan potong konstan; G97 putaran konstan diterapkan pada offset kerja dan tool offset baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada offset kerja diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada offset kerja dan tool offset, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar offset kerja dan tool offset. Ruang subbab sebelumnya ("Penerapan offset kerja dan tool offset pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan offset kerja dan tool offset pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem M03/M04/M05 mengatur arah dan henti spindel dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian pertanyaan terbuka seputar offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang offset kerja dalam pertanyaan terbuka seputar offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: offset kerja dan tool offset dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G96 kecepatan potong konstan; G97 putaran konstan. Pembaca dikenalkan pada kosakata pokoknya — offset kerja; tool offset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar offset kerja dan tool offset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada offset kerja dan tool offset bertumpu pada pakem kelompok ini: laju penghasilan geram menentukan waktu pemesinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal offset kerja dan tool offset dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar offset kerja dan tool offset diambil kasus yang memuat offset kerja, lalu offset kerja dan tool offset dikerjakan mengikuti pakem putaran spindel n = 1000 Cs / (pi D) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data offset kerja dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga offset kerja dan tool offset harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model offset kerja dan tool offset") dan subbab berikutnya ("Sintesis sementara mengenai offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai offset kerja dan tool offset", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar offset kerja dan tool offset dengan pakem M03/M04/M05 mengatur arah dan henti spindel; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan offset kerja dan tool offset secara tepat dalam rangkaian pertanyaan terbuka seputar offset kerja dan tool offset. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai offset kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai offset kerja dalam pertanyaan terbuka seputar offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti offset kerja dan tool offset sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: putaran spindel n = 1000 Cs / (pi D). Pembaca dikenalkan pada kosakata pokoknya — offset kerja; tool offset — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar offset kerja dan tool offset, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur offset kerja dan tool offset diringkas oleh pakem kelompok berikut: M03/M04/M05 mengatur arah dan henti spindel. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi offset kerja dan tool offset pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus offset kerja dari awal sampai akhir: rumusan soal, penerapan pakem G90 absolut; G91 inkremental pada offset kerja dan tool offset, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data offset kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang offset kerja dan tool offset dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar offset kerja dan tool offset. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang offset kerja dan tool offset" sebagai bekal masuk; tanpa bekal itu, offset kerja dan tool offset kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar offset kerja dan tool offset untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)". Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem laju penghasilan geram menentukan waktu pemesinan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil offset kerja dan tool offset sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui mekanisme mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) langkah demi langkah; Bukti, data, dan contoh pendukung mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary); Penerapan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada kasus nyata; Pertanyaan terbuka terkait mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) secara tepat dalam rangkaian pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mesin CNC: arsitektur (bed — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme mesin CNC: arsitektur (bed dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok spindle pada subbab ini</li>
    <li>Pokok axis X/Y/Z pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Istilah penyusunnya — mesin CNC: arsitektur (bed; spindle; axis X/Y/Z — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) diringkas oleh pakem kelompok berikut: laju penghasilan geram menentukan waktu pemesinan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesin CNC: arsitektur (bed dari awal sampai akhir: rumusan soal, penerapan pakem kekasaran permukaan memburuk dengan feed besar pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesin CNC: arsitektur (bed yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem umur pahat Taylor: V T^n = C; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem laju penghasilan geram menentukan waktu pemesinan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) secara tepat dalam rangkaian pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Pada akhir subbab, pembaca sanggup membedakan mesin CNC: arsitektur (bed dari spindle dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung mesin CNC: arsitektur (bed pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: umur pahat Taylor: V T^n = C. Unsur istilah yang menyusunnya (mesin CNC: arsitektur (bed; spindle; axis X/Y/Z) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) diringkas oleh pakem kelompok berikut: M03/M04/M05 mengatur arah dan henti spindel. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesin CNC: arsitektur (bed dari awal sampai akhir: rumusan soal, penerapan pakem G90 absolut; G91 inkremental pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesin CNC: arsitektur (bed yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) langkah demi langkah") dan subbab berikutnya ("Penerapan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem kekasaran permukaan memburuk dengan feed besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) secara tepat dalam rangkaian pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mesin CNC: arsitektur (bed — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan mesin CNC: arsitektur (bed dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok spindle pada subbab ini</li>
    <li>Pokok axis X/Y/Z pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Istilah penyusunnya — mesin CNC: arsitektur (bed; spindle; axis X/Y/Z — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) diringkas oleh pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus mesin CNC: arsitektur (bed dari awal sampai akhir: rumusan soal, penerapan pakem kekasaran permukaan memburuk dengan feed besar pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data mesin CNC: arsitektur (bed yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") dan subbab berikutnya ("Pertanyaan terbuka terkait mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)" sebagai bekal masuk; tanpa bekal itu, mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem laju penghasilan geram menentukan waktu pemesinan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem G96 kecepatan potong konstan; G97 putaran konstan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) secara tepat dalam rangkaian pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai mesin CNC: arsitektur (bed — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait mesin CNC: arsitektur (bed dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok spindle pada subbab ini</li>
    <li>Pokok axis X/Y/Z pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary), dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: laju penghasilan geram menentukan waktu pemesinan. Unsur istilah yang menyusunnya (mesin CNC: arsitektur (bed; spindle; axis X/Y/Z) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: umur pahat Taylor: V T^n = C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) yang memuat mesin CNC: arsitektur (bed: diketahui dan ditanyakan ditulis lebih dulu, pakem putaran spindel n = 1000 Cs / (pi D) diterapkan pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mesin CNC: arsitektur (bed diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Ruang subbab sebelumnya ("Penerapan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem kekasaran permukaan memburuk dengan feed besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) secara tepat dalam rangkaian pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok mesin CNC: arsitektur (bed tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang mesin CNC: arsitektur (bed dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok spindle pada subbab ini</li>
    <li>Pokok axis X/Y/Z pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G90 absolut; G91 inkremental. Unsur istilah yang menyusunnya (mesin CNC: arsitektur (bed; spindle; axis X/Y/Z) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) bertumpu pada pakem kelompok ini: G96 kecepatan potong konstan; G97 putaran konstan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) diambil kasus yang memuat mesin CNC: arsitektur (bed, lalu mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dikerjakan mengikuti pakem kekasaran permukaan memburuk dengan feed besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesin CNC: arsitektur (bed dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)" sebagai bekal masuk; tanpa bekal itu, mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dengan pakem umur pahat Taylor: V T^n = C; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) secara tepat dalam rangkaian pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Pada akhir subbab, pembaca sanggup membedakan mesin CNC: arsitektur (bed dari spindle dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan mesin CNC: arsitektur (bed dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok spindle pada subbab ini</li>
    <li>Pokok axis X/Y/Z pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary), dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G96 kecepatan potong konstan; G97 putaran konstan. Unsur istilah yang menyusunnya (mesin CNC: arsitektur (bed; spindle; axis X/Y/Z) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: umur pahat Taylor: V T^n = C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) yang memuat mesin CNC: arsitektur (bed: diketahui dan ditanyakan ditulis lebih dulu, pakem kekasaran permukaan memburuk dengan feed besar diterapkan pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada mesin CNC: arsitektur (bed diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)" sebagai bekal masuk; tanpa bekal itu, mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem G90 absolut; G91 inkremental dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (umur pahat Taylor: V T^n = C); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) secara tepat dalam rangkaian pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil mesin CNC: arsitektur (bed dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam mesin CNC: arsitektur (bed dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok spindle pada subbab ini</li>
    <li>Pokok axis X/Y/Z pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G96 kecepatan potong konstan; G97 putaran konstan. Unsur istilah yang menyusunnya (mesin CNC: arsitektur (bed; spindle; axis X/Y/Z) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) bertumpu pada pakem kelompok ini: G90 absolut; G91 inkremental. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) diambil kasus yang memuat mesin CNC: arsitektur (bed, lalu mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dikerjakan mengikuti pakem M03/M04/M05 mengatur arah dan henti spindel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data mesin CNC: arsitektur (bed dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)" sebagai bekal masuk; tanpa bekal itu, mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang DNC dan program transfer". Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dengan pakem putaran spindel n = 1000 Cs / (pi D); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Salah tafsir yang lazim tentang DNC dan program transfer</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui besaran penentu dan hubungan dasar DNC dan program transfer; Bukti, data, dan contoh pendukung DNC dan program transfer; Penerapan DNC dan program transfer pada kasus nyata; Batas keabsahan dan kegagalan model DNC dan program transfer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang DNC dan program transfer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar DNC dan program transfer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DNC dan program transfer secara tepat dalam rangkaian salah tafsir yang lazim tentang DNC dan program transfer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok program transfer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang DNC dan program transfer</li>
    <li>Pokok hubungan dasar DNC pada subbab ini</li>
    <li>Pokok program transfer pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DNC dan program transfer sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: putaran spindel n = 1000 Cs / (pi D). Unsur istilah yang menyusunnya (program transfer) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang DNC dan program transfer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DNC dan program transfer diringkas oleh pakem kelompok berikut: G90 absolut; G91 inkremental. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DNC dan program transfer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus program transfer dari awal sampai akhir: rumusan soal, penerapan pakem M03/M04/M05 mengatur arah dan henti spindel pada DNC dan program transfer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data program transfer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DNC dan program transfer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang DNC dan program transfer. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung DNC dan program transfer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DNC dan program transfer meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang DNC dan program transfer. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung DNC dan program transfer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem G96 kecepatan potong konstan; G97 putaran konstan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DNC dan program transfer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DNC dan program transfer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang DNC dan program transfer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem G90 absolut; G91 inkremental, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung DNC dan program transfer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DNC dan program transfer secara tepat dalam rangkaian salah tafsir yang lazim tentang DNC dan program transfer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil program transfer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang DNC dan program transfer</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DNC pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DNC dan program transfer, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G90 absolut; G91 inkremental. Unsur istilah yang menyusunnya (program transfer) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang DNC dan program transfer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kekasaran permukaan memburuk dengan feed besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DNC dan program transfer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DNC dan program transfer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang DNC dan program transfer yang memuat program transfer: diketahui dan ditanyakan ditulis lebih dulu, pakem G96 kecepatan potong konstan; G97 putaran konstan diterapkan pada DNC dan program transfer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada program transfer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DNC dan program transfer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang DNC dan program transfer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DNC dan program transfer") dan subbab berikutnya ("Penerapan DNC dan program transfer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar DNC dan program transfer" sebagai bekal masuk; tanpa bekal itu, DNC dan program transfer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan DNC dan program transfer pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem umur pahat Taylor: V T^n = C dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan DNC dan program transfer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DNC dan program transfer secara tepat dalam rangkaian salah tafsir yang lazim tentang DNC dan program transfer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok program transfer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DNC dalam salah tafsir yang lazim tentang DNC dan program transfer</li>
    <li>Pokok program transfer pada kasus nyata pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DNC dan program transfer sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: kekasaran permukaan memburuk dengan feed besar. Istilah penyusunnya — program transfer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang DNC dan program transfer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DNC dan program transfer diringkas oleh pakem kelompok berikut: M03/M04/M05 mengatur arah dan henti spindel. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DNC dan program transfer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus program transfer dari awal sampai akhir: rumusan soal, penerapan pakem G96 kecepatan potong konstan; G97 putaran konstan pada DNC dan program transfer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data program transfer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DNC dan program transfer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang DNC dan program transfer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DNC dan program transfer") dan subbab berikutnya ("Batas keabsahan dan kegagalan model DNC dan program transfer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung DNC dan program transfer" sebagai bekal masuk; tanpa bekal itu, DNC dan program transfer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model DNC dan program transfer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem G90 absolut; G91 inkremental; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DNC dan program transfer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DNC dan program transfer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang DNC dan program transfer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem M03/M04/M05 mengatur arah dan henti spindel, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model DNC dan program transfer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DNC dan program transfer secara tepat dalam rangkaian salah tafsir yang lazim tentang DNC dan program transfer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok program transfer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang DNC dan program transfer</li>
    <li>Pokok kegagalan model DNC pada subbab ini</li>
    <li>Pokok program transfer pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DNC dan program transfer dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — laju penghasilan geram menentukan waktu pemesinan. Istilah penyusunnya — program transfer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang DNC dan program transfer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DNC dan program transfer bertumpu pada pakem kelompok ini: M03/M04/M05 mengatur arah dan henti spindel. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DNC dan program transfer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang DNC dan program transfer diambil kasus yang memuat program transfer, lalu DNC dan program transfer dikerjakan mengikuti pakem kekasaran permukaan memburuk dengan feed besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program transfer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DNC dan program transfer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang DNC dan program transfer. Ruang subbab sebelumnya ("Penerapan DNC dan program transfer pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai DNC dan program transfer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan DNC dan program transfer pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, DNC dan program transfer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai DNC dan program transfer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang DNC dan program transfer dengan pakem putaran spindel n = 1000 Cs / (pi D); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai DNC dan program transfer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DNC dan program transfer secara tepat dalam rangkaian salah tafsir yang lazim tentang DNC dan program transfer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil program transfer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DNC dalam salah tafsir yang lazim tentang DNC dan program transfer</li>
    <li>Pokok program transfer pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DNC dan program transfer dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — kekasaran permukaan memburuk dengan feed besar. Unsur istilah yang menyusunnya (program transfer) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang DNC dan program transfer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DNC dan program transfer bertumpu pada pakem kelompok ini: G90 absolut; G91 inkremental. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DNC dan program transfer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang DNC dan program transfer diambil kasus yang memuat program transfer, lalu DNC dan program transfer dikerjakan mengikuti pakem umur pahat Taylor: V T^n = C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program transfer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DNC dan program transfer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang DNC dan program transfer. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model DNC dan program transfer") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DNC dan program transfer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model DNC dan program transfer" sebagai bekal masuk; tanpa bekal itu, DNC dan program transfer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam DNC dan program transfer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang DNC dan program transfer dengan pakem putaran spindel n = 1000 Cs / (pi D); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DNC dan program transfer, kekeliruan khas pembaca adalah tertukar antara program transfer dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam DNC dan program transfer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DNC dan program transfer secara tepat dalam rangkaian salah tafsir yang lazim tentang DNC dan program transfer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai program transfer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DNC dalam salah tafsir yang lazim tentang DNC dan program transfer</li>
    <li>Pokok program transfer pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DNC dan program transfer dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — laju penghasilan geram menentukan waktu pemesinan. Istilah penyusunnya — program transfer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang DNC dan program transfer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DNC dan program transfer bertumpu pada pakem kelompok ini: putaran spindel n = 1000 Cs / (pi D). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DNC dan program transfer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang DNC dan program transfer diambil kasus yang memuat program transfer, lalu DNC dan program transfer dikerjakan mengikuti pakem kekasaran permukaan memburuk dengan feed besar sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data program transfer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DNC dan program transfer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang DNC dan program transfer. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DNC dan program transfer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai DNC dan program transfer" sebagai bekal masuk; tanpa bekal itu, DNC dan program transfer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang DNC dan program transfer untuk dipakai pada bab berikutnya, "Pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08". Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang DNC dan program transfer dengan pakem G90 absolut; G91 inkremental; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08; Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah; Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 secara tepat dalam rangkaian pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Pada akhir subbab, pembaca sanggup membedakan g-code (G00 dari g02/03 dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian g-code (G00 dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: putaran spindel n = 1000 Cs / (pi D). Istilah penyusunnya — g-code (G00; g02/03; g54–59) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: laju penghasilan geram menentukan waktu pemesinan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 yang memuat g-code (G00: diketahui dan ditanyakan ditulis lebih dulu, pakem kekasaran permukaan memburuk dengan feed besar diterapkan pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada g-code (G00 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 meletakkan bekal bagi seluruh rangkaian pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem umur pahat Taylor: V T^n = C dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 secara tepat dalam rangkaian pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Pada akhir subbab, pembaca sanggup membedakan g-code (G00 dari g02/03 dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok hubungan dasar g-code (G00 pada subbab ini</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); kerangka kerja terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G96 kecepatan potong konstan; G97 putaran konstan. Unsur istilah yang menyusunnya (g-code (G00; g02/03; g54–59)) diurai lebih dulu, sebab kekeliruan pada pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 bertumpu pada pakem kelompok ini: G90 absolut; G91 inkremental. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 diambil kasus yang memuat g-code (G00, lalu g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dikerjakan mengikuti pakem M03/M04/M05 mengatur arah dan henti spindel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data g-code (G00 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan pakem kekasaran permukaan memburuk dengan feed besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, kekeliruan khas pembaca adalah tertukar antara g-code (G00 dan g02/03, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 secara tepat dalam rangkaian pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai g-code (G00 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme g-code (G00 dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — laju penghasilan geram menentukan waktu pemesinan. Istilah penyusunnya — g-code (G00; g02/03; g54–59) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 bertumpu pada pakem kelompok ini: kekasaran permukaan memburuk dengan feed besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 diambil kasus yang memuat g-code (G00, lalu g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dikerjakan mengikuti pakem G90 absolut; G91 inkremental sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data g-code (G00 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") dan subbab berikutnya ("Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08" sebagai bekal masuk; tanpa bekal itu, g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan pakem M03/M04/M05 mengatur arah dan henti spindel; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, kekeliruan khas pembaca adalah tertukar antara g-code (G00 dan g02/03, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 secara tepat dalam rangkaian pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok g-code (G00 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan g-code (G00 dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — kekasaran permukaan memburuk dengan feed besar. Unsur istilah yang menyusunnya (g-code (G00; g02/03; g54–59)) diurai lebih dulu, sebab kekeliruan pada pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 bertumpu pada pakem kelompok ini: putaran spindel n = 1000 Cs / (pi D). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 diambil kasus yang memuat g-code (G00, lalu g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dikerjakan mengikuti pakem G90 absolut; G91 inkremental sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data g-code (G00 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah") dan subbab berikutnya ("Sintesis sementara mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan pakem laju penghasilan geram menentukan waktu pemesinan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, kekeliruan khas pembaca adalah tertukar antara g-code (G00 dan g02/03, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 secara tepat dalam rangkaian pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok g-code (G00 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai g-code (G00 dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G90 absolut; G91 inkremental. Unsur istilah yang menyusunnya (g-code (G00; g02/03; g54–59)) diurai lebih dulu, sebab kekeliruan pada pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 bertumpu pada pakem kelompok ini: laju penghasilan geram menentukan waktu pemesinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 diambil kasus yang memuat g-code (G00, lalu g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dikerjakan mengikuti pakem M03/M04/M05 mengatur arah dan henti spindel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data g-code (G00 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 untuk dipakai pada bab berikutnya, "Bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik". Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dengan pakem kekasaran permukaan memburuk dengan feed besar; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini; Mekanisme perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik langkah demi langkah; Salah tafsir yang lazim mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik; Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G96 kecepatan potong konstan; G97 putaran konstan. Istilah penyusunnya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik bertumpu pada pakem kelompok ini: laju penghasilan geram menentukan waktu pemesinan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diambil kasus yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dikerjakan mengikuti pakem G90 absolut; G91 inkremental sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab berikutnya ("Mekanisme perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ke depan, hasilnya diteruskan ke "Mekanisme perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan pakem umur pahat Taylor: V T^n = C; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik langkah demi langkah dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G90 absolut; G91 inkremental. Istilah penyusunnya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: umur pahat Taylor: V T^n = C. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik: diketahui dan ditanyakan ditulis lebih dulu, pakem putaran spindel n = 1000 Cs / (pi D) diterapkan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem kekasaran permukaan memburuk dengan feed besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (umur pahat Taylor: V T^n = C); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Pada akhir subbab, pembaca sanggup membedakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — laju penghasilan geram menentukan waktu pemesinan. Istilah penyusunnya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik bertumpu pada pakem kelompok ini: kekasaran permukaan memburuk dengan feed besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diambil kasus yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dikerjakan mengikuti pakem G90 absolut; G91 inkremental sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan pakem G96 kecepatan potong konstan; G97 putaran konstan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, kekeliruan khas pembaca adalah tertukar antara perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Pada akhir subbab, pembaca sanggup membedakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Istilah penyusunnya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diringkas oleh pakem kelompok berikut: laju penghasilan geram menentukan waktu pemesinan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari awal sampai akhir: rumusan soal, penerapan pakem G96 kecepatan potong konstan; G97 putaran konstan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem umur pahat Taylor: V T^n = C; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Istilah penyusunnya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: laju penghasilan geram menentukan waktu pemesinan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik: diketahui dan ditanyakan ditulis lebih dulu, pakem putaran spindel n = 1000 Cs / (pi D) diterapkan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem umur pahat Taylor: V T^n = C dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik secara tepat dalam rangkaian bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G96 kecepatan potong konstan; G97 putaran konstan. Pembaca dikenalkan pada kosakata pokoknya — perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik bertumpu pada pakem kelompok ini: G90 absolut; G91 inkremental. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik diambil kasus yang memuat perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik, lalu perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dikerjakan mengikuti pakem M03/M04/M05 mengatur arah dan henti spindel sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik" sebagai bekal masuk; tanpa bekal itu, perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan". Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dengan pakem putaran spindel n = 1000 Cs / (pi D); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui mekanisme simulasi kering (dry run) dan keselamatan saat menjalankan langkah demi langkah; Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan; Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan; Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme simulasi kering (dry run) dan keselamatan saat menjalankan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok simulasi kering (dry run) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme simulasi kering (dry run) dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simulasi kering (dry run) dan keselamatan saat menjalankan, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: umur pahat Taylor: V T^n = C. Unsur istilah yang menyusunnya (simulasi kering (dry run); keselamatan saat menjalankan) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simulasi kering (dry run) dan keselamatan saat menjalankan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simulasi kering (dry run) dan keselamatan saat menjalankan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan yang memuat simulasi kering (dry run): diketahui dan ditanyakan ditulis lebih dulu, pakem laju penghasilan geram menentukan waktu pemesinan diterapkan pada simulasi kering (dry run) dan keselamatan saat menjalankan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simulasi kering (dry run) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simulasi kering (dry run) dan keselamatan saat menjalankan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, simulasi kering (dry run) dan keselamatan saat menjalankan meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem putaran spindel n = 1000 Cs / (pi D) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada simulasi kering (dry run) dan keselamatan saat menjalankan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (G96 kecepatan potong konstan; G97 putaran konstan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Pada akhir subbab, pembaca sanggup membedakan simulasi kering (dry run) dari keselamatan saat menjalankan dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung simulasi kering (dry run) pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi kering (dry run) dan keselamatan saat menjalankan sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: G90 absolut; G91 inkremental. Unsur istilah yang menyusunnya (simulasi kering (dry run); keselamatan saat menjalankan) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi kering (dry run) dan keselamatan saat menjalankan diringkas oleh pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi kering (dry run) dan keselamatan saat menjalankan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi kering (dry run) dari awal sampai akhir: rumusan soal, penerapan pakem M03/M04/M05 mengatur arah dan henti spindel pada simulasi kering (dry run) dan keselamatan saat menjalankan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi kering (dry run) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi kering (dry run) dan keselamatan saat menjalankan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Mekanisme simulasi kering (dry run) dan keselamatan saat menjalankan langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme simulasi kering (dry run) dan keselamatan saat menjalankan langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, simulasi kering (dry run) dan keselamatan saat menjalankan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem kekasaran permukaan memburuk dengan feed besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi kering (dry run) dan keselamatan saat menjalankan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simulasi kering (dry run) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok kegagalan model simulasi kering (dry run) pada subbab ini</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simulasi kering (dry run) dan keselamatan saat menjalankan, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: umur pahat Taylor: V T^n = C. Istilah penyusunnya — simulasi kering (dry run); keselamatan saat menjalankan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: M03/M04/M05 mengatur arah dan henti spindel. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simulasi kering (dry run) dan keselamatan saat menjalankan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simulasi kering (dry run) dan keselamatan saat menjalankan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan yang memuat simulasi kering (dry run): diketahui dan ditanyakan ditulis lebih dulu, pakem kekasaran permukaan memburuk dengan feed besar diterapkan pada simulasi kering (dry run) dan keselamatan saat menjalankan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simulasi kering (dry run) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simulasi kering (dry run) dan keselamatan saat menjalankan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan" sebagai bekal masuk; tanpa bekal itu, simulasi kering (dry run) dan keselamatan saat menjalankan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem G90 absolut; G91 inkremental dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simulasi kering (dry run) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai simulasi kering (dry run) dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah simulasi kering (dry run) dan keselamatan saat menjalankan, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: M03/M04/M05 mengatur arah dan henti spindel. Unsur istilah yang menyusunnya (simulasi kering (dry run); keselamatan saat menjalankan) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kekasaran permukaan memburuk dengan feed besar. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks simulasi kering (dry run) dan keselamatan saat menjalankan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada simulasi kering (dry run) dan keselamatan saat menjalankan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan yang memuat simulasi kering (dry run): diketahui dan ditanyakan ditulis lebih dulu, pakem laju penghasilan geram menentukan waktu pemesinan diterapkan pada simulasi kering (dry run) dan keselamatan saat menjalankan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada simulasi kering (dry run) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada simulasi kering (dry run) dan keselamatan saat menjalankan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan" sebagai bekal masuk; tanpa bekal itu, simulasi kering (dry run) dan keselamatan saat menjalankan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem G90 absolut; G91 inkremental dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada simulasi kering (dry run) dan keselamatan saat menjalankan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kekasaran permukaan memburuk dengan feed besar); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Pada akhir subbab, pembaca sanggup membedakan simulasi kering (dry run) dari keselamatan saat menjalankan dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan simulasi kering (dry run) dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi kering (dry run) dan keselamatan saat menjalankan sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: kekasaran permukaan memburuk dengan feed besar. Pembaca dikenalkan pada kosakata pokoknya — simulasi kering (dry run); keselamatan saat menjalankan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi kering (dry run) dan keselamatan saat menjalankan diringkas oleh pakem kelompok berikut: putaran spindel n = 1000 Cs / (pi D). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi kering (dry run) dan keselamatan saat menjalankan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi kering (dry run) dari awal sampai akhir: rumusan soal, penerapan pakem M03/M04/M05 mengatur arah dan henti spindel pada simulasi kering (dry run) dan keselamatan saat menjalankan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi kering (dry run) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi kering (dry run) dan keselamatan saat menjalankan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan" sebagai bekal masuk; tanpa bekal itu, simulasi kering (dry run) dan keselamatan saat menjalankan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam simulasi kering (dry run) dan keselamatan saat menjalankan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem umur pahat Taylor: V T^n = C; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi kering (dry run) dan keselamatan saat menjalankan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada simulasi kering (dry run) dan keselamatan saat menjalankan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem putaran spindel n = 1000 Cs / (pi D), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil simulasi kering (dry run) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam simulasi kering (dry run) dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi kering (dry run) dan keselamatan saat menjalankan sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: G96 kecepatan potong konstan; G97 putaran konstan. Unsur istilah yang menyusunnya (simulasi kering (dry run); keselamatan saat menjalankan) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi kering (dry run) dan keselamatan saat menjalankan diringkas oleh pakem kelompok berikut: umur pahat Taylor: V T^n = C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi kering (dry run) dan keselamatan saat menjalankan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi kering (dry run) dari awal sampai akhir: rumusan soal, penerapan pakem putaran spindel n = 1000 Cs / (pi D) pada simulasi kering (dry run) dan keselamatan saat menjalankan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi kering (dry run) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi kering (dry run) dan keselamatan saat menjalankan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Sintesis sementara mengenai simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan" sebagai bekal masuk; tanpa bekal itu, simulasi kering (dry run) dan keselamatan saat menjalankan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai simulasi kering (dry run) dan keselamatan saat menjalankan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem G90 absolut; G91 inkremental; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi kering (dry run) dan keselamatan saat menjalankan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan simulasi kering (dry run) dan keselamatan saat menjalankan secara tepat dalam rangkaian pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai simulasi kering (dry run) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai simulasi kering (dry run) dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti simulasi kering (dry run) dan keselamatan saat menjalankan sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: laju penghasilan geram menentukan waktu pemesinan. Unsur istilah yang menyusunnya (simulasi kering (dry run); keselamatan saat menjalankan) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur simulasi kering (dry run) dan keselamatan saat menjalankan diringkas oleh pakem kelompok berikut: umur pahat Taylor: V T^n = C. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi simulasi kering (dry run) dan keselamatan saat menjalankan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus simulasi kering (dry run) dari awal sampai akhir: rumusan soal, penerapan pakem M03/M04/M05 mengatur arah dan henti spindel pada simulasi kering (dry run) dan keselamatan saat menjalankan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data simulasi kering (dry run) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang simulasi kering (dry run) dan keselamatan saat menjalankan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam simulasi kering (dry run) dan keselamatan saat menjalankan" sebagai bekal masuk; tanpa bekal itu, simulasi kering (dry run) dan keselamatan saat menjalankan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code". Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem putaran spindel n = 1000 Cs / (pi D); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil simulasi kering (dry run) dan keselamatan saat menjalankan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: G96 kecepatan potong konstan; G97 putaran konstan. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: laju penghasilan geram menentukan waktu pemesinan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem M03/M04/M05 mengatur arah dan henti spindel diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem umur pahat Taylor: V T^n = C dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (laju penghasilan geram menentukan waktu pemesinan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: kekasaran permukaan memburuk dengan feed besar. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: M03/M04/M05 mengatur arah dan henti spindel. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem G96 kecepatan potong konstan; G97 putaran konstan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem putaran spindel n = 1000 Cs / (pi D); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — kekasaran permukaan memburuk dengan feed besar. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: putaran spindel n = 1000 Cs / (pi D). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem umur pahat Taylor: V T^n = C sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code dengan pakem G96 kecepatan potong konstan; G97 putaran konstan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Teknologi Pemesinan dan CNC — G96 kecepatan potong konstan; G97 putaran konstan. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: kekasaran permukaan memburuk dengan feed besar. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem laju penghasilan geram menentukan waktu pemesinan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Teknik Produksi dan Manufaktur, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code dengan pakem umur pahat Taylor: V T^n = C; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: putaran spindel n = 1000 Cs / (pi D). Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem G90 absolut; G91 inkremental diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem kekasaran permukaan memburuk dengan feed besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Teknologi Pemesinan dan CNC: G90 absolut; G91 inkremental. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: putaran spindel n = 1000 Cs / (pi D). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem umur pahat Taylor: V T^n = C pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Teknik Produksi dan Manufaktur ditopang oleh pakem kekasaran permukaan memburuk dengan feed besar; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem putaran spindel n = 1000 Cs / (pi D), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Teknologi Pemesinan dan CNC: umur pahat Taylor: V T^n = C. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: G96 kecepatan potong konstan; G97 putaran konstan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem putaran spindel n = 1000 Cs / (pi D) diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Teknologi Pemesinan dan CNC. Pada peta cabang Teknik Produksi dan Manufaktur, pokok ini bertumpu pada pakem kekasaran permukaan memburuk dengan feed besar dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
