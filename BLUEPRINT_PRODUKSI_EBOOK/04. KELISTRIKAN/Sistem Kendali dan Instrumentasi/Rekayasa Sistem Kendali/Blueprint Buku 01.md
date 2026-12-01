<h1>Sistem Kendali Loop Terbuka dan Tertutup</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> Loop terbuka vs tertutup; feedback control; set-point; error; gangguan; contoh aplikasi di rumah (AC) dan industri. TIDAK membahas transfer function (dibahas di Buku 03, rumpun Rekayasa Sistem Kendali)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (MATLAB/Simulink memodelkan dan mensimulasikan kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (MATLAB/Simulink memodelkan dan mensimulasikan kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: sistem Kendali Loop Terbuka dan Tertutup untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang set-point". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Batas keabsahan uraian tentang set-point</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung set-point; Batas keabsahan dan kegagalan model set-point; Salah tafsir yang lazim mengenai set-point; Sejarah singkat pemahaman tentang set-point. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang set-point sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian batas keabsahan uraian tentang set-point. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil set-point dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang set-point</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung set-point pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: set-point dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — set-point — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang set-point. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada set-point bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal set-point dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang set-point diambil kasus yang memuat set-point, lalu set-point dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data set-point dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga set-point harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang set-point. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, set-point meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang set-point. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang set-point dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian batas keabsahan uraian tentang set-point. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok set-point tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang set-point</li>
    <li>Pokok kegagalan model set-point pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti set-point sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Unsur istilah yang menyusunnya (set-point) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang set-point umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur set-point diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi set-point pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus set-point dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada set-point, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data set-point yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang set-point dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang set-point. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung set-point") dan subbab berikutnya ("Salah tafsir yang lazim mengenai set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil set-point sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian batas keabsahan uraian tentang set-point. Pada akhir subbab, pembaca sanggup membedakan set-point dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang set-point.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai set-point dalam batas keabsahan uraian tentang set-point</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah set-point, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (set-point) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang set-point umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks set-point.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada set-point, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang set-point yang memuat set-point: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada set-point baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada set-point diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada set-point, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model set-point") dan subbab berikutnya ("Sejarah singkat pemahaman tentang set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada set-point ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian batas keabsahan uraian tentang set-point. Pada akhir subbab, pembaca sanggup membedakan set-point dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang set-point.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang set-point dalam batas keabsahan uraian tentang set-point</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti set-point sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — set-point — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang set-point. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur set-point diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi set-point pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus set-point dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada set-point, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data set-point yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang set-point dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai set-point") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil set-point sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian batas keabsahan uraian tentang set-point. Pada akhir subbab, pembaca sanggup membedakan set-point dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang set-point.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam set-point dalam batas keabsahan uraian tentang set-point</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah set-point, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — set-point — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang set-point. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks set-point.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada set-point, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang set-point yang memuat set-point: diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada set-point baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada set-point diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada set-point, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang set-point untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang set-point". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sejarah perkembangan pemahaman tentang set-point</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar set-point; Batas keabsahan dan kegagalan model set-point; Pertanyaan terbuka terkait set-point; Teknik pengukuran yang terkait dengan set-point. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang set-point sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang set-point. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai set-point — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang set-point</li>
    <li>Pokok hubungan dasar set-point pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: set-point dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — set-point — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang set-point, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada set-point bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal set-point dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang set-point diambil kasus yang memuat set-point, lalu set-point dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data set-point dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga set-point harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang set-point. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, set-point meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang set-point. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang set-point dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada set-point, kekeliruan khas pembaca adalah tertukar antara set-point dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang set-point. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai set-point — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang set-point</li>
    <li>Pokok kegagalan model set-point pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah set-point, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — set-point — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang set-point. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks set-point.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada set-point, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang set-point yang memuat set-point: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada set-point baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada set-point diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada set-point, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang set-point. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar set-point") dan subbab berikutnya ("Pertanyaan terbuka terkait set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang set-point. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok set-point tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait set-point dalam sejarah perkembangan pemahaman tentang set-point</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti set-point sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — set-point — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang set-point, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur set-point diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi set-point pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus set-point dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada set-point, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data set-point yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang set-point dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model set-point") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil set-point sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang set-point. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok set-point tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan set-point dalam sejarah perkembangan pemahaman tentang set-point</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti set-point sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (set-point) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang set-point umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur set-point diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi set-point pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus set-point dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada set-point, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data set-point yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang set-point dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait set-point") dan subbab berikutnya ("Sintesis sementara mengenai set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil set-point sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada set-point rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang set-point. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ruang keadaan melengkapi fungsi transfer, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang set-point. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil set-point dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai set-point dalam sejarah perkembangan pemahaman tentang set-point</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: set-point dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — set-point — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang set-point, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada set-point bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal set-point dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang set-point diambil kasus yang memuat set-point, lalu set-point dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data set-point dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga set-point harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang set-point untuk dipakai pada bab berikutnya, "Set-point". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang set-point dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Set-point</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme set-point langkah demi langkah; Bukti, data, dan contoh pendukung set-point; Batas keabsahan dan kegagalan model set-point; Salah tafsir yang lazim mengenai set-point. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan set-point sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme set-point langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian set-point. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai set-point — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme set-point langkah demi langkah dalam set-point</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: set-point dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — set-point — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam set-point. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada set-point bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal set-point dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi set-point diambil kasus yang memuat set-point, lalu set-point dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data set-point dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga set-point harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam set-point. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, set-point meletakkan bekal bagi seluruh rangkaian set-point. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan set-point dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada set-point, kekeliruan khas pembaca adalah tertukar antara set-point dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian set-point. Pada akhir subbab, pembaca sanggup membedakan set-point dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam set-point.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam set-point</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung set-point pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: set-point dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (set-point) diurai lebih dulu, sebab kekeliruan pada set-point umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada set-point bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal set-point dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi set-point diambil kasus yang memuat set-point, lalu set-point dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data set-point dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga set-point harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme set-point langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme set-point langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan set-point dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian set-point. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai set-point — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam set-point</li>
    <li>Pokok kegagalan model set-point pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: set-point dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — set-point — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di set-point, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada set-point bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal set-point dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi set-point diambil kasus yang memuat set-point, lalu set-point dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data set-point dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga set-point harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam set-point. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung set-point") dan subbab berikutnya ("Salah tafsir yang lazim mengenai set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan set-point dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian set-point. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai set-point — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai set-point dalam set-point</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah set-point, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — set-point — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di set-point, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks set-point.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada set-point, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang set-point yang memuat set-point: diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada set-point baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada set-point diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada set-point, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model set-point") dan subbab berikutnya ("Sintesis sementara mengenai set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada set-point ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ruang keadaan melengkapi fungsi transfer); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian set-point. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai set-point — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai set-point dalam set-point</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah set-point, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — set-point — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam set-point. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks set-point.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada set-point, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang set-point yang memuat set-point: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada set-point baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada set-point diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada set-point, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal set-point untuk dipakai pada bab berikutnya, "Teknik analisis terkait loop terbuka vs tertutup". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait loop terbuka vs tertutup</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar loop terbuka vs tertutup; Mekanisme loop terbuka vs tertutup langkah demi langkah; Bukti, data, dan contoh pendukung loop terbuka vs tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait loop terbuka vs tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian teknik analisis terkait loop terbuka vs tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loop terbuka vs tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian loop terbuka vs tertutup dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop terbuka vs tertutup dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (loop terbuka vs tertutup) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait loop terbuka vs tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop terbuka vs tertutup bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop terbuka vs tertutup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait loop terbuka vs tertutup diambil kasus yang memuat loop terbuka vs tertutup, lalu loop terbuka vs tertutup dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop terbuka vs tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop terbuka vs tertutup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, loop terbuka vs tertutup meletakkan bekal bagi seluruh rangkaian teknik analisis terkait loop terbuka vs tertutup. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait loop terbuka vs tertutup dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian teknik analisis terkait loop terbuka vs tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loop terbuka vs tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Pokok hubungan dasar loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop terbuka vs tertutup dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (loop terbuka vs tertutup) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait loop terbuka vs tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop terbuka vs tertutup bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop terbuka vs tertutup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait loop terbuka vs tertutup diambil kasus yang memuat loop terbuka vs tertutup, lalu loop terbuka vs tertutup dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop terbuka vs tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop terbuka vs tertutup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait loop terbuka vs tertutup. Ruang subbab sebelumnya ("Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme loop terbuka vs tertutup langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait loop terbuka vs tertutup dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loop terbuka vs tertutup, kekeliruan khas pembaca adalah tertukar antara loop terbuka vs tertutup dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme loop terbuka vs tertutup langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian teknik analisis terkait loop terbuka vs tertutup. Pada akhir subbab, pembaca sanggup membedakan loop terbuka vs tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait loop terbuka vs tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme loop terbuka vs tertutup langkah demi langkah dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop terbuka vs tertutup sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — loop terbuka vs tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait loop terbuka vs tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop terbuka vs tertutup diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop terbuka vs tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop terbuka vs tertutup dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada loop terbuka vs tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop terbuka vs tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop terbuka vs tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait loop terbuka vs tertutup. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") dan subbab berikutnya ("Bukti, data, dan contoh pendukung loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop terbuka vs tertutup sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada loop terbuka vs tertutup rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait loop terbuka vs tertutup. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ruang keadaan melengkapi fungsi transfer, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian teknik analisis terkait loop terbuka vs tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loop terbuka vs tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop terbuka vs tertutup sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (loop terbuka vs tertutup) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait loop terbuka vs tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop terbuka vs tertutup diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop terbuka vs tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop terbuka vs tertutup dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada loop terbuka vs tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop terbuka vs tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop terbuka vs tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait loop terbuka vs tertutup. Ruang subbab sebelumnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") dan subbab berikutnya ("Penerapan loop terbuka vs tertutup pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme loop terbuka vs tertutup langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan loop terbuka vs tertutup pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop terbuka vs tertutup sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan loop terbuka vs tertutup pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian teknik analisis terkait loop terbuka vs tertutup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loop terbuka vs tertutup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan loop terbuka vs tertutup pada kasus nyata dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop terbuka vs tertutup dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — loop terbuka vs tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait loop terbuka vs tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop terbuka vs tertutup bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop terbuka vs tertutup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait loop terbuka vs tertutup diambil kasus yang memuat loop terbuka vs tertutup, lalu loop terbuka vs tertutup dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop terbuka vs tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop terbuka vs tertutup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait loop terbuka vs tertutup. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung loop terbuka vs tertutup") dan subbab berikutnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait loop terbuka vs tertutup dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loop terbuka vs tertutup, kekeliruan khas pembaca adalah tertukar antara loop terbuka vs tertutup dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Batas keabsahan dan kegagalan model loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian teknik analisis terkait loop terbuka vs tertutup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loop terbuka vs tertutup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Pokok kegagalan model loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop terbuka vs tertutup sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — loop terbuka vs tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait loop terbuka vs tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop terbuka vs tertutup diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop terbuka vs tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop terbuka vs tertutup dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada loop terbuka vs tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop terbuka vs tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop terbuka vs tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait loop terbuka vs tertutup. Ruang subbab sebelumnya ("Penerapan loop terbuka vs tertutup pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan loop terbuka vs tertutup pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop terbuka vs tertutup sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian teknik analisis terkait loop terbuka vs tertutup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil loop terbuka vs tertutup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup dalam teknik analisis terkait loop terbuka vs tertutup</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop terbuka vs tertutup, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (loop terbuka vs tertutup) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait loop terbuka vs tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop terbuka vs tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop terbuka vs tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait loop terbuka vs tertutup yang memuat loop terbuka vs tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada loop terbuka vs tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop terbuka vs tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop terbuka vs tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait loop terbuka vs tertutup. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait loop terbuka vs tertutup untuk dipakai pada bab berikutnya, "Bukti dan data mengenai error". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Bukti dan data mengenai error</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian error dan kedudukannya dalam bab ini; Mekanisme error langkah demi langkah; Bukti, data, dan contoh pendukung error; Penerapan error pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai error sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian error dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian bukti dan data mengenai error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian error dalam bukti dan data mengenai error</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: error dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (error) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada error bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai error diambil kasus yang memuat error, lalu error dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai error. Ruang subbab berikutnya ("Mekanisme error langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, error meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai error. Ke depan, hasilnya diteruskan ke "Mekanisme error langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai error dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme error langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian bukti dan data mengenai error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme error langkah demi langkah dalam bukti dan data mengenai error</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah error, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai error yang memuat error: diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian error dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian error dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada error ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer loop tertutup G/(1+GH)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian bukti dan data mengenai error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai error</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung error pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah error, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai error yang memuat error: diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme error langkah demi langkah") dan subbab berikutnya ("Penerapan error pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme error langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan error pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan error pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian bukti dan data mengenai error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan error pada kasus nyata dalam bukti dan data mengenai error</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah error, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai error yang memuat error: diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung error") dan subbab berikutnya ("Batas keabsahan dan kegagalan model error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung error" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada error ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ruang keadaan melengkapi fungsi transfer); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian bukti dan data mengenai error. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai error</li>
    <li>Pokok kegagalan model error pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah error, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai error yang memuat error: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan error pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan error pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian bukti dan data mengenai error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam error dalam bukti dan data mengenai error</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti error sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (error) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur error diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus error dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai error. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model error") dan subbab berikutnya ("Sintesis sementara mengenai error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model error" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil error sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian bukti dan data mengenai error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai error dalam bukti dan data mengenai error</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti error sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur error diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus error dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai error. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam error" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai error untuk dipakai pada bab berikutnya, "Pendalaman: feedback control". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil error sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pendalaman: feedback control</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian feedback control dan kedudukannya dalam bab ini; Penerapan feedback control pada kasus nyata; Pertanyaan terbuka terkait feedback control; Sejarah singkat pemahaman tentang feedback control. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: feedback control sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian feedback control dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan feedback control secara tepat dalam rangkaian pendalaman: feedback control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok feedback control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian feedback control dalam pendalaman: feedback control</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti feedback control sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — feedback control — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: feedback control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur feedback control diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi feedback control pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus feedback control dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada feedback control, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data feedback control yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang feedback control dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: feedback control. Ruang subbab berikutnya ("Penerapan feedback control pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, feedback control meletakkan bekal bagi seluruh rangkaian pendalaman: feedback control. Ke depan, hasilnya diteruskan ke "Penerapan feedback control pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil feedback control sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan feedback control pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan feedback control secara tepat dalam rangkaian pendalaman: feedback control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai feedback control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan feedback control pada kasus nyata dalam pendalaman: feedback control</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah feedback control, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — feedback control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: feedback control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks feedback control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada feedback control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: feedback control yang memuat feedback control: diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada feedback control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada feedback control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada feedback control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: feedback control. Ruang subbab sebelumnya ("Pengertian feedback control dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait feedback control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian feedback control dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, feedback control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait feedback control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada feedback control ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer loop tertutup G/(1+GH)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait feedback control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan feedback control secara tepat dalam rangkaian pendalaman: feedback control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok feedback control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait feedback control dalam pendalaman: feedback control</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti feedback control sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — feedback control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: feedback control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur feedback control diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi feedback control pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus feedback control dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada feedback control, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data feedback control yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang feedback control dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: feedback control. Ruang subbab sebelumnya ("Penerapan feedback control pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang feedback control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan feedback control pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, feedback control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang feedback control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil feedback control sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang feedback control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan feedback control secara tepat dalam rangkaian pendalaman: feedback control. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai feedback control — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang feedback control dalam pendalaman: feedback control</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: feedback control dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — feedback control — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: feedback control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada feedback control bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal feedback control dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: feedback control diambil kasus yang memuat feedback control, lalu feedback control dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data feedback control dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga feedback control harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: feedback control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait feedback control") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan feedback control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait feedback control" sebagai bekal masuk; tanpa bekal itu, feedback control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan feedback control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: feedback control dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan feedback control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan feedback control secara tepat dalam rangkaian pendalaman: feedback control. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok feedback control tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan feedback control dalam pendalaman: feedback control</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah feedback control, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (feedback control) diurai lebih dulu, sebab kekeliruan pada pendalaman: feedback control umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks feedback control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada feedback control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: feedback control yang memuat feedback control: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada feedback control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada feedback control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada feedback control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: feedback control. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang feedback control") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam feedback control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang feedback control" sebagai bekal masuk; tanpa bekal itu, feedback control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam feedback control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada feedback control ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer loop tertutup G/(1+GH)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam feedback control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan feedback control secara tepat dalam rangkaian pendalaman: feedback control. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil feedback control dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam feedback control dalam pendalaman: feedback control</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah feedback control, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — feedback control — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: feedback control. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks feedback control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada feedback control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: feedback control yang memuat feedback control: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada feedback control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada feedback control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada feedback control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: feedback control. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan feedback control") dan subbab berikutnya ("Sintesis sementara mengenai feedback control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan feedback control" sebagai bekal masuk; tanpa bekal itu, feedback control kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai feedback control", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai feedback control</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan feedback control secara tepat dalam rangkaian pendalaman: feedback control. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil feedback control dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai feedback control dalam pendalaman: feedback control</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah feedback control, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — feedback control — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: feedback control, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks feedback control.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada feedback control, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: feedback control yang memuat feedback control: diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada feedback control baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada feedback control diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada feedback control, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: feedback control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam feedback control") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam feedback control" sebagai bekal masuk; tanpa bekal itu, feedback control kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: feedback control untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar contoh aplikasi di rumah (AC) dan industri; Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri; Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh aplikasi di rumah (AC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian contoh aplikasi di rumah (AC) dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh aplikasi di rumah (AC) dan industri dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — contoh aplikasi di rumah (AC); industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh aplikasi di rumah (AC) dan industri bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh aplikasi di rumah (AC) dan industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri diambil kasus yang memuat contoh aplikasi di rumah (AC), lalu contoh aplikasi di rumah (AC) dan industri dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh aplikasi di rumah (AC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh aplikasi di rumah (AC) dan industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh aplikasi di rumah (AC) dan industri meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh aplikasi di rumah (AC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok hubungan dasar contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh aplikasi di rumah (AC) dan industri, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — contoh aplikasi di rumah (AC); industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh aplikasi di rumah (AC) dan industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri yang memuat contoh aplikasi di rumah (AC): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada contoh aplikasi di rumah (AC) dan industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh aplikasi di rumah (AC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh aplikasi di rumah (AC) dan industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer loop tertutup G/(1+GH)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh aplikasi di rumah (AC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh aplikasi di rumah (AC) dan industri dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — contoh aplikasi di rumah (AC); industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh aplikasi di rumah (AC) dan industri bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh aplikasi di rumah (AC) dan industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri diambil kasus yang memuat contoh aplikasi di rumah (AC), lalu contoh aplikasi di rumah (AC) dan industri dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh aplikasi di rumah (AC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh aplikasi di rumah (AC) dan industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar contoh aplikasi di rumah (AC) dan industri" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh aplikasi di rumah (AC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok kegagalan model contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh aplikasi di rumah (AC) dan industri dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — contoh aplikasi di rumah (AC); industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh aplikasi di rumah (AC) dan industri bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh aplikasi di rumah (AC) dan industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri diambil kasus yang memuat contoh aplikasi di rumah (AC), lalu contoh aplikasi di rumah (AC) dan industri dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh aplikasi di rumah (AC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh aplikasi di rumah (AC) dan industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh aplikasi di rumah (AC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh aplikasi di rumah (AC) dan industri sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (contoh aplikasi di rumah (AC); industri) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh aplikasi di rumah (AC) dan industri diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh aplikasi di rumah (AC) dan industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh aplikasi di rumah (AC) dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada contoh aplikasi di rumah (AC) dan industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh aplikasi di rumah (AC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh aplikasi di rumah (AC) dan industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Sintesis sementara mengenai contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh aplikasi di rumah (AC) dan industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh aplikasi di rumah (AC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai contoh aplikasi di rumah (AC) dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh aplikasi di rumah (AC) dan industri, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — contoh aplikasi di rumah (AC); industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh aplikasi di rumah (AC) dan industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri yang memuat contoh aplikasi di rumah (AC): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada contoh aplikasi di rumah (AC) dan industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh aplikasi di rumah (AC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan contoh aplikasi di rumah (AC) dan industri untuk dipakai pada bab berikutnya, "Pendalaman: error". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pendalaman: error</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar error; Bukti, data, dan contoh pendukung error; Batas keabsahan dan kegagalan model error; Pertanyaan terbuka terkait error. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: error sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian pendalaman: error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: error</li>
    <li>Pokok hubungan dasar error pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah error, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — error — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: error. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: error yang memuat error: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: error dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, error meletakkan bekal bagi seluruh rangkaian pendalaman: error. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada error ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kompensator lead mendahului fasa; lag mengikutinya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian pendalaman: error. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: error</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung error pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti error sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur error diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus error dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: error. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar error") dan subbab berikutnya ("Batas keabsahan dan kegagalan model error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar error" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil error sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian pendalaman: error. Pada akhir subbab, pembaca sanggup membedakan error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: error</li>
    <li>Pokok kegagalan model error pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: error dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada error bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: error diambil kasus yang memuat error, lalu error dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: error. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung error") dan subbab berikutnya ("Pertanyaan terbuka terkait error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung error" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: error dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian pendalaman: error. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait error dalam pendalaman: error</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: error dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: error, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada error bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: error diambil kasus yang memuat error, lalu error dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model error") dan subbab berikutnya ("Sintesis sementara mengenai error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model error" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: error dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian pendalaman: error. Pada akhir subbab, pembaca sanggup membedakan error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: error.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai error dalam pendalaman: error</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti error sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (error) diurai lebih dulu, sebab kekeliruan pada pendalaman: error umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur error diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus error dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: error dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait error" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: error untuk dipakai pada bab berikutnya, "Bukti dan data mengenai loop terbuka vs tertutup". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil error sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti dan data mengenai loop terbuka vs tertutup</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme loop terbuka vs tertutup langkah demi langkah; Bukti, data, dan contoh pendukung loop terbuka vs tertutup; Batas keabsahan dan kegagalan model loop terbuka vs tertutup; Sejarah singkat pemahaman tentang loop terbuka vs tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai loop terbuka vs tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme loop terbuka vs tertutup langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian bukti dan data mengenai loop terbuka vs tertutup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loop terbuka vs tertutup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme loop terbuka vs tertutup langkah demi langkah dalam bukti dan data mengenai loop terbuka vs tertutup</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop terbuka vs tertutup dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — loop terbuka vs tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai loop terbuka vs tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop terbuka vs tertutup bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop terbuka vs tertutup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai loop terbuka vs tertutup diambil kasus yang memuat loop terbuka vs tertutup, lalu loop terbuka vs tertutup dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop terbuka vs tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop terbuka vs tertutup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai loop terbuka vs tertutup. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, loop terbuka vs tertutup meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai loop terbuka vs tertutup. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai loop terbuka vs tertutup dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loop terbuka vs tertutup, kekeliruan khas pembaca adalah tertukar antara loop terbuka vs tertutup dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian bukti dan data mengenai loop terbuka vs tertutup. Pada akhir subbab, pembaca sanggup membedakan loop terbuka vs tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai loop terbuka vs tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai loop terbuka vs tertutup</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop terbuka vs tertutup dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (loop terbuka vs tertutup) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai loop terbuka vs tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop terbuka vs tertutup bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop terbuka vs tertutup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai loop terbuka vs tertutup diambil kasus yang memuat loop terbuka vs tertutup, lalu loop terbuka vs tertutup dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop terbuka vs tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop terbuka vs tertutup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme loop terbuka vs tertutup langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai loop terbuka vs tertutup dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian bukti dan data mengenai loop terbuka vs tertutup. Pada akhir subbab, pembaca sanggup membedakan loop terbuka vs tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai loop terbuka vs tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai loop terbuka vs tertutup</li>
    <li>Pokok kegagalan model loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop terbuka vs tertutup sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — loop terbuka vs tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai loop terbuka vs tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop terbuka vs tertutup diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop terbuka vs tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop terbuka vs tertutup dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada loop terbuka vs tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop terbuka vs tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop terbuka vs tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung loop terbuka vs tertutup") dan subbab berikutnya ("Sejarah singkat pemahaman tentang loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop terbuka vs tertutup sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian bukti dan data mengenai loop terbuka vs tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loop terbuka vs tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang loop terbuka vs tertutup dalam bukti dan data mengenai loop terbuka vs tertutup</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop terbuka vs tertutup, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — loop terbuka vs tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai loop terbuka vs tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop terbuka vs tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop terbuka vs tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai loop terbuka vs tertutup yang memuat loop terbuka vs tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada loop terbuka vs tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop terbuka vs tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop terbuka vs tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian bukti dan data mengenai loop terbuka vs tertutup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil loop terbuka vs tertutup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup dalam bukti dan data mengenai loop terbuka vs tertutup</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop terbuka vs tertutup sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (loop terbuka vs tertutup) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai loop terbuka vs tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop terbuka vs tertutup diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop terbuka vs tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop terbuka vs tertutup dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada loop terbuka vs tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop terbuka vs tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop terbuka vs tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai loop terbuka vs tertutup. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai loop terbuka vs tertutup untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop terbuka vs tertutup sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri; Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri; Salah tafsir yang lazim mengenai contoh aplikasi di rumah (AC) dan industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh aplikasi di rumah (AC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian contoh aplikasi di rumah (AC) dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh aplikasi di rumah (AC) dan industri, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (contoh aplikasi di rumah (AC); industri) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh aplikasi di rumah (AC) dan industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri yang memuat contoh aplikasi di rumah (AC): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada contoh aplikasi di rumah (AC) dan industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh aplikasi di rumah (AC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh aplikasi di rumah (AC) dan industri meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh aplikasi di rumah (AC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh aplikasi di rumah (AC) dan industri dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — contoh aplikasi di rumah (AC); industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh aplikasi di rumah (AC) dan industri bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh aplikasi di rumah (AC) dan industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri diambil kasus yang memuat contoh aplikasi di rumah (AC), lalu contoh aplikasi di rumah (AC) dan industri dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh aplikasi di rumah (AC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh aplikasi di rumah (AC) dan industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian contoh aplikasi di rumah (AC) dan industri dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh aplikasi di rumah (AC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok kegagalan model contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh aplikasi di rumah (AC) dan industri, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (contoh aplikasi di rumah (AC); industri) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh aplikasi di rumah (AC) dan industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri yang memuat contoh aplikasi di rumah (AC): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada contoh aplikasi di rumah (AC) dan industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh aplikasi di rumah (AC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Salah tafsir yang lazim mengenai contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai contoh aplikasi di rumah (AC) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai contoh aplikasi di rumah (AC) dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh aplikasi di rumah (AC) dan industri sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — contoh aplikasi di rumah (AC); industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh aplikasi di rumah (AC) dan industri diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh aplikasi di rumah (AC) dan industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh aplikasi di rumah (AC) dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada contoh aplikasi di rumah (AC) dan industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh aplikasi di rumah (AC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh aplikasi di rumah (AC) dan industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh aplikasi di rumah (AC) dan industri sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada contoh aplikasi di rumah (AC) dan industri rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh aplikasi di rumah (AC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti contoh aplikasi di rumah (AC) dan industri sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Unsur istilah yang menyusunnya (contoh aplikasi di rumah (AC); industri) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur contoh aplikasi di rumah (AC) dan industri diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi contoh aplikasi di rumah (AC) dan industri pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus contoh aplikasi di rumah (AC) dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada contoh aplikasi di rumah (AC) dan industri, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data contoh aplikasi di rumah (AC) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang contoh aplikasi di rumah (AC) dan industri dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Sejarah singkat pemahaman tentang contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai contoh aplikasi di rumah (AC) dan industri" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil contoh aplikasi di rumah (AC) dan industri sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh aplikasi di rumah (AC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang contoh aplikasi di rumah (AC) dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh aplikasi di rumah (AC) dan industri, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — contoh aplikasi di rumah (AC); industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh aplikasi di rumah (AC) dan industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri yang memuat contoh aplikasi di rumah (AC): diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada contoh aplikasi di rumah (AC) dan industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh aplikasi di rumah (AC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait contoh aplikasi di rumah (AC) dan industri" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Pada akhir subbab, pembaca sanggup membedakan contoh aplikasi di rumah (AC) dari industri dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh aplikasi di rumah (AC) dan industri dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — contoh aplikasi di rumah (AC); industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh aplikasi di rumah (AC) dan industri bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh aplikasi di rumah (AC) dan industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri diambil kasus yang memuat contoh aplikasi di rumah (AC), lalu contoh aplikasi di rumah (AC) dan industri dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh aplikasi di rumah (AC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh aplikasi di rumah (AC) dan industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang contoh aplikasi di rumah (AC) dan industri" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang loop terbuka vs tertutup". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang contoh aplikasi di rumah (AC) dan industri dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh aplikasi di rumah (AC) dan industri, kekeliruan khas pembaca adalah tertukar antara contoh aplikasi di rumah (AC) dan industri, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang loop terbuka vs tertutup</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar loop terbuka vs tertutup; Penerapan loop terbuka vs tertutup pada kasus nyata; Sejarah singkat pemahaman tentang loop terbuka vs tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang loop terbuka vs tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian batas keabsahan uraian tentang loop terbuka vs tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loop terbuka vs tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian loop terbuka vs tertutup dalam batas keabsahan uraian tentang loop terbuka vs tertutup</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop terbuka vs tertutup, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (loop terbuka vs tertutup) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang loop terbuka vs tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop terbuka vs tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop terbuka vs tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang loop terbuka vs tertutup yang memuat loop terbuka vs tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada loop terbuka vs tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop terbuka vs tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop terbuka vs tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, loop terbuka vs tertutup meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang loop terbuka vs tertutup. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian batas keabsahan uraian tentang loop terbuka vs tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loop terbuka vs tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang loop terbuka vs tertutup</li>
    <li>Pokok hubungan dasar loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop terbuka vs tertutup dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — loop terbuka vs tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang loop terbuka vs tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop terbuka vs tertutup bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop terbuka vs tertutup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang loop terbuka vs tertutup diambil kasus yang memuat loop terbuka vs tertutup, lalu loop terbuka vs tertutup dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop terbuka vs tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop terbuka vs tertutup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang loop terbuka vs tertutup. Ruang subbab sebelumnya ("Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan loop terbuka vs tertutup pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan loop terbuka vs tertutup pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang loop terbuka vs tertutup dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loop terbuka vs tertutup, kekeliruan khas pembaca adalah tertukar antara loop terbuka vs tertutup dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan loop terbuka vs tertutup pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian batas keabsahan uraian tentang loop terbuka vs tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loop terbuka vs tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan loop terbuka vs tertutup pada kasus nyata dalam batas keabsahan uraian tentang loop terbuka vs tertutup</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop terbuka vs tertutup, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — loop terbuka vs tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang loop terbuka vs tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop terbuka vs tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop terbuka vs tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang loop terbuka vs tertutup yang memuat loop terbuka vs tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada loop terbuka vs tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop terbuka vs tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop terbuka vs tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") dan subbab berikutnya ("Sejarah singkat pemahaman tentang loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada loop terbuka vs tertutup ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Nyquist: Z = N + P mengelilingi titik -1+j0); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian batas keabsahan uraian tentang loop terbuka vs tertutup. Pada akhir subbab, pembaca sanggup membedakan loop terbuka vs tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang loop terbuka vs tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang loop terbuka vs tertutup dalam batas keabsahan uraian tentang loop terbuka vs tertutup</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop terbuka vs tertutup dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — loop terbuka vs tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang loop terbuka vs tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop terbuka vs tertutup bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop terbuka vs tertutup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang loop terbuka vs tertutup diambil kasus yang memuat loop terbuka vs tertutup, lalu loop terbuka vs tertutup dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop terbuka vs tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop terbuka vs tertutup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan loop terbuka vs tertutup pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan loop terbuka vs tertutup pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang loop terbuka vs tertutup dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian batas keabsahan uraian tentang loop terbuka vs tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loop terbuka vs tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai loop terbuka vs tertutup dalam batas keabsahan uraian tentang loop terbuka vs tertutup</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop terbuka vs tertutup sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — loop terbuka vs tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang loop terbuka vs tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop terbuka vs tertutup diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop terbuka vs tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop terbuka vs tertutup dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada loop terbuka vs tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop terbuka vs tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop terbuka vs tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang loop terbuka vs tertutup. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang loop terbuka vs tertutup untuk dipakai pada bab berikutnya, "Studi kasus: error pada sistem nyata". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop terbuka vs tertutup sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Studi kasus: error pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian error dan kedudukannya dalam bab ini; Mekanisme error langkah demi langkah; Batas keabsahan dan kegagalan model error; Teknik pengukuran yang terkait dengan error. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: error pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian error dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian studi kasus: error pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai error — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian error dalam studi kasus: error pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah error, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: error pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: error pada sistem nyata yang memuat error: diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: error pada sistem nyata. Ruang subbab berikutnya ("Mekanisme error langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, error meletakkan bekal bagi seluruh rangkaian studi kasus: error pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme error langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme error langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian studi kasus: error pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok error tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme error langkah demi langkah dalam studi kasus: error pada sistem nyata</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: error dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: error pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada error bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: error pada sistem nyata diambil kasus yang memuat error, lalu error dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: error pada sistem nyata. Ruang subbab sebelumnya ("Pengertian error dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian error dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: error pada sistem nyata dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada error, kekeliruan khas pembaca adalah tertukar antara error dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian studi kasus: error pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil error dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: error pada sistem nyata</li>
    <li>Pokok kegagalan model error pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah error, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (error) diurai lebih dulu, sebab kekeliruan pada studi kasus: error pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks error.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada error, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: error pada sistem nyata yang memuat error: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada error baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada error diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada error, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: error pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme error langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme error langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian studi kasus: error pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: error pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan error dalam studi kasus: error pada sistem nyata</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti error sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: error pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur error diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi error pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus error dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada error, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data error yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang error dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: error pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model error") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model error" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam error", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil error sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada error rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: error pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ruang keadaan melengkapi fungsi transfer, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam error</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan error secara tepat dalam rangkaian studi kasus: error pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan error dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: error pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam error dalam studi kasus: error pada sistem nyata</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: error dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — error — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: error pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada error bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal error dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: error pada sistem nyata diambil kasus yang memuat error, lalu error dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data error dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga error harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: error pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan error") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan error" sebagai bekal masuk; tanpa bekal itu, error kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: error pada sistem nyata untuk dipakai pada bab berikutnya, "Keterkaitan gangguan dengan bahasan lain di buku ini". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: error pada sistem nyata dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Keterkaitan gangguan dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian gangguan dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar gangguan; Penerapan gangguan pada kasus nyata; Salah tafsir yang lazim mengenai gangguan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan gangguan dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian gangguan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian keterkaitan gangguan dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gangguan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian gangguan dalam keterkaitan gangguan dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gangguan sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gangguan diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gangguan dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gangguan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gangguan meletakkan bekal bagi seluruh rangkaian keterkaitan gangguan dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gangguan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian keterkaitan gangguan dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gangguan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan gangguan dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar gangguan pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gangguan, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan gangguan dengan bahasan lain di buku ini yang memuat gangguan: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gangguan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian gangguan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan gangguan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian gangguan dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan gangguan pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (MATLAB/Simulink memodelkan dan mensimulasikan kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan gangguan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian keterkaitan gangguan dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan gangguan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan gangguan dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan gangguan pada kasus nyata dalam keterkaitan gangguan dengan bahasan lain di buku ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gangguan sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (gangguan) diurai lebih dulu, sebab kekeliruan pada keterkaitan gangguan dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gangguan diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gangguan dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gangguan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gangguan") dan subbab berikutnya ("Salah tafsir yang lazim mengenai gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar gangguan" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gangguan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada gangguan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian keterkaitan gangguan dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok gangguan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai gangguan dalam keterkaitan gangguan dengan bahasan lain di buku ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gangguan, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan gangguan dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan gangguan dengan bahasan lain di buku ini yang memuat gangguan: diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gangguan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan gangguan dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan gangguan pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan gangguan pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ruang keadaan melengkapi fungsi transfer); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian keterkaitan gangguan dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gangguan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gangguan dalam keterkaitan gangguan dengan bahasan lain di buku ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gangguan, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (gangguan) diurai lebih dulu, sebab kekeliruan pada keterkaitan gangguan dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan gangguan dengan bahasan lain di buku ini yang memuat gangguan: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gangguan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai gangguan") dan subbab berikutnya ("Sintesis sementara mengenai gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai gangguan" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ruang keadaan melengkapi fungsi transfer); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian keterkaitan gangguan dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gangguan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gangguan dalam keterkaitan gangguan dengan bahasan lain di buku ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gangguan sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gangguan diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gangguan dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gangguan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan gangguan dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan gangguan" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan gangguan dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang set-point". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gangguan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Salah tafsir yang lazim tentang set-point</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian set-point dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung set-point; Batas keabsahan dan kegagalan model set-point; Sejarah singkat pemahaman tentang set-point. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang set-point sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian set-point dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian salah tafsir yang lazim tentang set-point. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai set-point — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian set-point dalam salah tafsir yang lazim tentang set-point</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti set-point sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (set-point) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang set-point umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur set-point diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi set-point pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus set-point dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada set-point, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data set-point yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang set-point dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, set-point meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang set-point. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil set-point sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian salah tafsir yang lazim tentang set-point. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil set-point dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang set-point</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung set-point pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: set-point dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — set-point — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang set-point. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada set-point bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal set-point dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang set-point diambil kasus yang memuat set-point, lalu set-point dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data set-point dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga set-point harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang set-point. Ruang subbab sebelumnya ("Pengertian set-point dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian set-point dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang set-point dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian salah tafsir yang lazim tentang set-point. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai set-point — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang set-point</li>
    <li>Pokok kegagalan model set-point pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah set-point, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — set-point — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang set-point. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks set-point.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada set-point, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang set-point yang memuat set-point: diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada set-point baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada set-point diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada set-point, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang set-point. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung set-point") dan subbab berikutnya ("Sejarah singkat pemahaman tentang set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian salah tafsir yang lazim tentang set-point. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai set-point — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang set-point dalam salah tafsir yang lazim tentang set-point</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah set-point, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — set-point — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang set-point. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks set-point.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada set-point, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang set-point yang memuat set-point: diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada set-point baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada set-point diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada set-point, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang set-point. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model set-point") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian salah tafsir yang lazim tentang set-point. Pada akhir subbab, pembaca sanggup membedakan set-point dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang set-point.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan set-point dalam salah tafsir yang lazim tentang set-point</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: set-point dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (set-point) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang set-point umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada set-point bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal set-point dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang set-point diambil kasus yang memuat set-point, lalu set-point dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data set-point dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga set-point harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang set-point. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang set-point") dan subbab berikutnya ("Sintesis sementara mengenai set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang set-point dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada set-point, kekeliruan khas pembaca adalah tertukar antara set-point dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian salah tafsir yang lazim tentang set-point. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai set-point — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai set-point dalam salah tafsir yang lazim tentang set-point</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: set-point dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — set-point — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang set-point, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada set-point bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal set-point dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang set-point diambil kasus yang memuat set-point, lalu set-point dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data set-point dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga set-point harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang set-point dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang set-point untuk dipakai pada bab berikutnya, "Model teoretis untuk loop terbuka vs tertutup". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang set-point dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Model teoretis untuk loop terbuka vs tertutup</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar loop terbuka vs tertutup; Mekanisme loop terbuka vs tertutup langkah demi langkah; Penerapan loop terbuka vs tertutup pada kasus nyata; Batas keabsahan dan kegagalan model loop terbuka vs tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk loop terbuka vs tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian model teoretis untuk loop terbuka vs tertutup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil loop terbuka vs tertutup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk loop terbuka vs tertutup</li>
    <li>Pokok hubungan dasar loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop terbuka vs tertutup, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — loop terbuka vs tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk loop terbuka vs tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop terbuka vs tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop terbuka vs tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk loop terbuka vs tertutup yang memuat loop terbuka vs tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada loop terbuka vs tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop terbuka vs tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop terbuka vs tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk loop terbuka vs tertutup. Ruang subbab berikutnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, loop terbuka vs tertutup meletakkan bekal bagi seluruh rangkaian model teoretis untuk loop terbuka vs tertutup. Ke depan, hasilnya diteruskan ke "Mekanisme loop terbuka vs tertutup langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada loop terbuka vs tertutup ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (MATLAB/Simulink memodelkan dan mensimulasikan kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme loop terbuka vs tertutup langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian model teoretis untuk loop terbuka vs tertutup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loop terbuka vs tertutup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme loop terbuka vs tertutup langkah demi langkah dalam model teoretis untuk loop terbuka vs tertutup</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop terbuka vs tertutup sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — loop terbuka vs tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk loop terbuka vs tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop terbuka vs tertutup diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop terbuka vs tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop terbuka vs tertutup dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada loop terbuka vs tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop terbuka vs tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop terbuka vs tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk loop terbuka vs tertutup. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") dan subbab berikutnya ("Penerapan loop terbuka vs tertutup pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan loop terbuka vs tertutup pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop terbuka vs tertutup sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada loop terbuka vs tertutup rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk loop terbuka vs tertutup. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan loop terbuka vs tertutup pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian model teoretis untuk loop terbuka vs tertutup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil loop terbuka vs tertutup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan loop terbuka vs tertutup pada kasus nyata dalam model teoretis untuk loop terbuka vs tertutup</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop terbuka vs tertutup sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — loop terbuka vs tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk loop terbuka vs tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop terbuka vs tertutup diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop terbuka vs tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop terbuka vs tertutup dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada loop terbuka vs tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop terbuka vs tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop terbuka vs tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme loop terbuka vs tertutup langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop terbuka vs tertutup sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada loop terbuka vs tertutup rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk loop terbuka vs tertutup. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Nyquist: Z = N + P mengelilingi titik -1+j0, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian model teoretis untuk loop terbuka vs tertutup. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loop terbuka vs tertutup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk loop terbuka vs tertutup</li>
    <li>Pokok kegagalan model loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop terbuka vs tertutup, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — loop terbuka vs tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk loop terbuka vs tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop terbuka vs tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop terbuka vs tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk loop terbuka vs tertutup yang memuat loop terbuka vs tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada loop terbuka vs tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop terbuka vs tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop terbuka vs tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan loop terbuka vs tertutup pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan loop terbuka vs tertutup pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian model teoretis untuk loop terbuka vs tertutup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil loop terbuka vs tertutup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang loop terbuka vs tertutup dalam model teoretis untuk loop terbuka vs tertutup</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop terbuka vs tertutup sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — loop terbuka vs tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk loop terbuka vs tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop terbuka vs tertutup diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop terbuka vs tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop terbuka vs tertutup dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada loop terbuka vs tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop terbuka vs tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop terbuka vs tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk loop terbuka vs tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") dan subbab berikutnya ("Sintesis sementara mengenai loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop terbuka vs tertutup sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian model teoretis untuk loop terbuka vs tertutup. Pada akhir subbab, pembaca sanggup membedakan loop terbuka vs tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk loop terbuka vs tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai loop terbuka vs tertutup dalam model teoretis untuk loop terbuka vs tertutup</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop terbuka vs tertutup, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — loop terbuka vs tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk loop terbuka vs tertutup, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop terbuka vs tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop terbuka vs tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk loop terbuka vs tertutup yang memuat loop terbuka vs tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada loop terbuka vs tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop terbuka vs tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop terbuka vs tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk loop terbuka vs tertutup. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk loop terbuka vs tertutup untuk dipakai pada bab berikutnya, "Keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar loop terbuka vs tertutup; Mekanisme loop terbuka vs tertutup langkah demi langkah; Bukti, data, dan contoh pendukung loop terbuka vs tertutup. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil loop terbuka vs tertutup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian loop terbuka vs tertutup dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop terbuka vs tertutup, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (loop terbuka vs tertutup) diurai lebih dulu, sebab kekeliruan pada keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop terbuka vs tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop terbuka vs tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini yang memuat loop terbuka vs tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada loop terbuka vs tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop terbuka vs tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop terbuka vs tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, loop terbuka vs tertutup meletakkan bekal bagi seluruh rangkaian keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan loop terbuka vs tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop terbuka vs tertutup, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — loop terbuka vs tertutup — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop terbuka vs tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop terbuka vs tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini yang memuat loop terbuka vs tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada loop terbuka vs tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop terbuka vs tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop terbuka vs tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian loop terbuka vs tertutup dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme loop terbuka vs tertutup langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada loop terbuka vs tertutup ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ruang keadaan melengkapi fungsi transfer); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme loop terbuka vs tertutup langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loop terbuka vs tertutup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme loop terbuka vs tertutup langkah demi langkah dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop terbuka vs tertutup sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — loop terbuka vs tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop terbuka vs tertutup diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop terbuka vs tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop terbuka vs tertutup dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada loop terbuka vs tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop terbuka vs tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop terbuka vs tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar loop terbuka vs tertutup") dan subbab berikutnya ("Bukti, data, dan contoh pendukung loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop terbuka vs tertutup sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada loop terbuka vs tertutup rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ruang keadaan melengkapi fungsi transfer, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan loop terbuka vs tertutup dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop terbuka vs tertutup, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — loop terbuka vs tertutup — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop terbuka vs tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop terbuka vs tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini yang memuat loop terbuka vs tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada loop terbuka vs tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop terbuka vs tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop terbuka vs tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme loop terbuka vs tertutup langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme loop terbuka vs tertutup langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai loop terbuka vs tertutup — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model loop terbuka vs tertutup pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah loop terbuka vs tertutup, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (loop terbuka vs tertutup) diurai lebih dulu, sebab kekeliruan pada keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks loop terbuka vs tertutup.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada loop terbuka vs tertutup, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini yang memuat loop terbuka vs tertutup: diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada loop terbuka vs tertutup baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada loop terbuka vs tertutup diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada loop terbuka vs tertutup, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung loop terbuka vs tertutup") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil loop terbuka vs tertutup dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan loop terbuka vs tertutup dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: loop terbuka vs tertutup dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (loop terbuka vs tertutup) diurai lebih dulu, sebab kekeliruan pada keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada loop terbuka vs tertutup bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal loop terbuka vs tertutup dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini diambil kasus yang memuat loop terbuka vs tertutup, lalu loop terbuka vs tertutup dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data loop terbuka vs tertutup dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga loop terbuka vs tertutup harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model loop terbuka vs tertutup") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada loop terbuka vs tertutup, kekeliruan khas pembaca adalah tertukar antara loop terbuka vs tertutup dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan loop terbuka vs tertutup secara tepat dalam rangkaian keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok loop terbuka vs tertutup tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam loop terbuka vs tertutup dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti loop terbuka vs tertutup sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (loop terbuka vs tertutup) diurai lebih dulu, sebab kekeliruan pada keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur loop terbuka vs tertutup diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi loop terbuka vs tertutup pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus loop terbuka vs tertutup dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada loop terbuka vs tertutup, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data loop terbuka vs tertutup yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang loop terbuka vs tertutup dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan loop terbuka vs tertutup") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan loop terbuka vs tertutup" sebagai bekal masuk; tanpa bekal itu, loop terbuka vs tertutup kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan loop terbuka vs tertutup dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Gangguan". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil loop terbuka vs tertutup sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Gangguan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar gangguan; Salah tafsir yang lazim mengenai gangguan; Sejarah singkat pemahaman tentang gangguan; Teknik pengukuran yang terkait dengan gangguan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan gangguan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian gangguan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gangguan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam gangguan</li>
    <li>Pokok hubungan dasar gangguan pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gangguan, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang gangguan yang memuat gangguan: diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gangguan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gangguan. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gangguan meletakkan bekal bagi seluruh rangkaian gangguan. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Nyquist: Z = N + P mengelilingi titik -1+j0); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian gangguan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gangguan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai gangguan dalam gangguan</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gangguan dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di gangguan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gangguan bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gangguan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gangguan diambil kasus yang memuat gangguan, lalu gangguan dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gangguan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gangguan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gangguan. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar gangguan") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar gangguan" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan gangguan dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada gangguan, kekeliruan khas pembaca adalah tertukar antara gangguan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian gangguan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gangguan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gangguan dalam gangguan</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gangguan dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gangguan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gangguan bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gangguan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi gangguan diambil kasus yang memuat gangguan, lalu gangguan dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gangguan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gangguan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam gangguan. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai gangguan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai gangguan" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan gangguan dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian gangguan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gangguan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gangguan dalam gangguan</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gangguan sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (gangguan) diurai lebih dulu, sebab kekeliruan pada gangguan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gangguan diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gangguan dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gangguan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini gangguan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang gangguan") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang gangguan" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gangguan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada gangguan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam gangguan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Nyquist: Z = N + P mengelilingi titik -1+j0, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian gangguan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gangguan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam gangguan dalam gangguan</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gangguan sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam gangguan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gangguan diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gangguan dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gangguan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam gangguan. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan gangguan" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal gangguan untuk dipakai pada bab berikutnya, "Studi kasus: gangguan pada sistem nyata". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gangguan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Studi kasus: gangguan pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian gangguan dan kedudukannya dalam bab ini; Mekanisme gangguan langkah demi langkah; Bukti, data, dan contoh pendukung gangguan; Pertanyaan terbuka terkait gangguan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: gangguan pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian gangguan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian studi kasus: gangguan pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gangguan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian gangguan dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gangguan dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: gangguan pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gangguan bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gangguan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: gangguan pada sistem nyata diambil kasus yang memuat gangguan, lalu gangguan dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gangguan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gangguan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: gangguan pada sistem nyata. Ruang subbab berikutnya ("Mekanisme gangguan langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, gangguan meletakkan bekal bagi seluruh rangkaian studi kasus: gangguan pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme gangguan langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: gangguan pada sistem nyata dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme gangguan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian studi kasus: gangguan pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gangguan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme gangguan langkah demi langkah dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gangguan, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: gangguan pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: gangguan pada sistem nyata yang memuat gangguan: diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gangguan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: gangguan pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian gangguan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian gangguan dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada gangguan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer loop tertutup G/(1+GH)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian studi kasus: gangguan pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai gangguan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung gangguan pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah gangguan, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: gangguan pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks gangguan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada gangguan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: gangguan pada sistem nyata yang memuat gangguan: diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada gangguan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada gangguan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada gangguan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: gangguan pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme gangguan langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme gangguan langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian studi kasus: gangguan pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil gangguan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait gangguan dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gangguan dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (gangguan) diurai lebih dulu, sebab kekeliruan pada studi kasus: gangguan pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gangguan bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gangguan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: gangguan pada sistem nyata diambil kasus yang memuat gangguan, lalu gangguan dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gangguan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gangguan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: gangguan pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung gangguan") dan subbab berikutnya ("Sejarah singkat pemahaman tentang gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung gangguan" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: gangguan pada sistem nyata dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian studi kasus: gangguan pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan gangguan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: gangguan pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang gangguan dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: gangguan dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: gangguan pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada gangguan bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal gangguan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: gangguan pada sistem nyata diambil kasus yang memuat gangguan, lalu gangguan dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data gangguan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga gangguan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: gangguan pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait gangguan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait gangguan" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: gangguan pada sistem nyata dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian studi kasus: gangguan pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan gangguan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: gangguan pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan gangguan dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gangguan sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — gangguan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: gangguan pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gangguan diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gangguan dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gangguan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: gangguan pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang gangguan") dan subbab berikutnya ("Sintesis sementara mengenai gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang gangguan" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai gangguan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gangguan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada gangguan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: gangguan pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ruang keadaan melengkapi fungsi transfer, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai gangguan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan gangguan secara tepat dalam rangkaian studi kasus: gangguan pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan gangguan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: gangguan pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai gangguan dalam studi kasus: gangguan pada sistem nyata</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti gangguan sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — gangguan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: gangguan pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur gangguan diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi gangguan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus gangguan dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada gangguan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data gangguan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang gangguan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: gangguan pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan gangguan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan gangguan" sebagai bekal masuk; tanpa bekal itu, gangguan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: gangguan pada sistem nyata untuk dipakai pada bab berikutnya, "Model teoretis untuk contoh aplikasi di rumah (AC) dan industri". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil gangguan sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Model teoretis untuk contoh aplikasi di rumah (AC) dan industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme contoh aplikasi di rumah (AC) dan industri langkah demi langkah; Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri; Penerapan contoh aplikasi di rumah (AC) dan industri pada kasus nyata; Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk contoh aplikasi di rumah (AC) dan industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme contoh aplikasi di rumah (AC) dan industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh aplikasi di rumah (AC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme contoh aplikasi di rumah (AC) dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh aplikasi di rumah (AC) dan industri dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — contoh aplikasi di rumah (AC); industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk contoh aplikasi di rumah (AC) dan industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh aplikasi di rumah (AC) dan industri bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh aplikasi di rumah (AC) dan industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk contoh aplikasi di rumah (AC) dan industri diambil kasus yang memuat contoh aplikasi di rumah (AC), lalu contoh aplikasi di rumah (AC) dan industri dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh aplikasi di rumah (AC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh aplikasi di rumah (AC) dan industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, contoh aplikasi di rumah (AC) dan industri meletakkan bekal bagi seluruh rangkaian model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk contoh aplikasi di rumah (AC) dan industri dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh aplikasi di rumah (AC) dan industri, kekeliruan khas pembaca adalah tertukar antara contoh aplikasi di rumah (AC) dan industri, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil contoh aplikasi di rumah (AC) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh aplikasi di rumah (AC) dan industri, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — contoh aplikasi di rumah (AC); industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh aplikasi di rumah (AC) dan industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk contoh aplikasi di rumah (AC) dan industri yang memuat contoh aplikasi di rumah (AC): diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada contoh aplikasi di rumah (AC) dan industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh aplikasi di rumah (AC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Mekanisme contoh aplikasi di rumah (AC) dan industri langkah demi langkah") dan subbab berikutnya ("Penerapan contoh aplikasi di rumah (AC) dan industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme contoh aplikasi di rumah (AC) dan industri langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan contoh aplikasi di rumah (AC) dan industri pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan contoh aplikasi di rumah (AC) dan industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok contoh aplikasi di rumah (AC) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan contoh aplikasi di rumah (AC) dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh aplikasi di rumah (AC) dan industri dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — contoh aplikasi di rumah (AC); industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh aplikasi di rumah (AC) dan industri bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh aplikasi di rumah (AC) dan industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk contoh aplikasi di rumah (AC) dan industri diambil kasus yang memuat contoh aplikasi di rumah (AC), lalu contoh aplikasi di rumah (AC) dan industri dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh aplikasi di rumah (AC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh aplikasi di rumah (AC) dan industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri") dan subbab berikutnya ("Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung contoh aplikasi di rumah (AC) dan industri" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk contoh aplikasi di rumah (AC) dan industri dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada contoh aplikasi di rumah (AC) dan industri, kekeliruan khas pembaca adalah tertukar antara contoh aplikasi di rumah (AC) dan industri, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Pada akhir subbab, pembaca sanggup membedakan contoh aplikasi di rumah (AC) dari industri dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok kegagalan model contoh aplikasi di rumah (AC) pada subbab ini</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: contoh aplikasi di rumah (AC) dan industri dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — contoh aplikasi di rumah (AC); industri — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk contoh aplikasi di rumah (AC) dan industri, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada contoh aplikasi di rumah (AC) dan industri bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal contoh aplikasi di rumah (AC) dan industri dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk contoh aplikasi di rumah (AC) dan industri diambil kasus yang memuat contoh aplikasi di rumah (AC), lalu contoh aplikasi di rumah (AC) dan industri dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data contoh aplikasi di rumah (AC) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga contoh aplikasi di rumah (AC) dan industri harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Penerapan contoh aplikasi di rumah (AC) dan industri pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan contoh aplikasi di rumah (AC) dan industri pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dan industri", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk contoh aplikasi di rumah (AC) dan industri dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dan industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan contoh aplikasi di rumah (AC) dan industri secara tepat dalam rangkaian model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Pada akhir subbab, pembaca sanggup membedakan contoh aplikasi di rumah (AC) dari industri dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan contoh aplikasi di rumah (AC) dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri</li>
    <li>Pokok industri pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah contoh aplikasi di rumah (AC) dan industri, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — contoh aplikasi di rumah (AC); industri — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks contoh aplikasi di rumah (AC) dan industri.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk contoh aplikasi di rumah (AC) dan industri yang memuat contoh aplikasi di rumah (AC): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada contoh aplikasi di rumah (AC) dan industri baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada contoh aplikasi di rumah (AC) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada contoh aplikasi di rumah (AC) dan industri, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk contoh aplikasi di rumah (AC) dan industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model contoh aplikasi di rumah (AC) dan industri" sebagai bekal masuk; tanpa bekal itu, contoh aplikasi di rumah (AC) dan industri kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk contoh aplikasi di rumah (AC) dan industri untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada set-point". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada contoh aplikasi di rumah (AC) dan industri ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Parameter penentu dan sensitivitasnya pada set-point</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme set-point langkah demi langkah; Bukti, data, dan contoh pendukung set-point; Pertanyaan terbuka terkait set-point; Sejarah singkat pemahaman tentang set-point. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada set-point sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme set-point langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada set-point. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil set-point dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme set-point langkah demi langkah dalam parameter penentu dan sensitivitasnya pada set-point</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah set-point, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (set-point) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada set-point umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks set-point.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada set-point, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada set-point yang memuat set-point: diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada set-point baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada set-point diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada set-point, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada set-point. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, set-point meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada set-point. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada set-point ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada set-point. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai set-point — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada set-point</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung set-point pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: set-point dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (set-point) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada set-point umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada set-point bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal set-point dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada set-point diambil kasus yang memuat set-point, lalu set-point dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data set-point dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga set-point harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada set-point. Ruang subbab sebelumnya ("Mekanisme set-point langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme set-point langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada set-point dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada set-point. Pada akhir subbab, pembaca sanggup membedakan set-point dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada set-point.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait set-point dalam parameter penentu dan sensitivitasnya pada set-point</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: set-point dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (set-point) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada set-point umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada set-point bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal set-point dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada set-point diambil kasus yang memuat set-point, lalu set-point dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data set-point dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga set-point harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada set-point. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung set-point") dan subbab berikutnya ("Sejarah singkat pemahaman tentang set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada set-point dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada set-point. Pada akhir subbab, pembaca sanggup membedakan set-point dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada set-point.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang set-point dalam parameter penentu dan sensitivitasnya pada set-point</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti set-point sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — set-point — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada set-point, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur set-point diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi set-point pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus set-point dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada set-point, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data set-point yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang set-point dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada set-point. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait set-point") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan set-point", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil set-point sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan set-point</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan set-point secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada set-point. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok set-point tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan set-point dalam parameter penentu dan sensitivitasnya pada set-point</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah set-point, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — set-point — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada set-point. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks set-point.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada set-point, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada set-point yang memuat set-point: diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada set-point baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada set-point diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada set-point, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada set-point. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang set-point") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang set-point" sebagai bekal masuk; tanpa bekal itu, set-point kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada set-point untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada set-point ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ruang keadaan melengkapi fungsi transfer); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sistem Kendali Loop Terbuka dan Tertutup" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (MATLAB/Simulink memodelkan dan mensimulasikan kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sistem Kendali Loop Terbuka dan Tertutup. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Rekayasa Sistem Kendali. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
