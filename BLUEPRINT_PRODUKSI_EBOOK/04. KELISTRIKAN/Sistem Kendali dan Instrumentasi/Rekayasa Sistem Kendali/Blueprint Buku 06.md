<h1>Kompensator: PID dan Lead-Lag</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> PID controller (proportional, integral, derivative); tuning (Ziegler-Nichols); lead/lag/lead-lag compensator;Bode plot shaping. TIDAK membahas kontrol digital (di rumpun Kendali Digital, Estimasi, dan Filter Kalman (Sistem Kendali dan Instrumentasi))</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag untuk dipakai pada bab berikutnya, "Mekanisme di balik tuning (Ziegler-Nichols)". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: kompensator: PID dan Lead-Lag. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Nyquist: Z = N + P mengelilingi titik -1+j0, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Mekanisme di balik tuning (Ziegler-Nichols)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui penerapan tuning (Ziegler-Nichols) pada kasus nyata; Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols); Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols); Pertanyaan terbuka terkait tuning (Ziegler-Nichols). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik tuning (Ziegler-Nichols) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan tuning (Ziegler-Nichols) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian mekanisme di balik tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan tuning (Ziegler-Nichols) pada kasus nyata dalam mekanisme di balik tuning (Ziegler-Nichols)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik tuning (Ziegler-Nichols). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tuning (Ziegler-Nichols) meletakkan bekal bagi seluruh rangkaian mekanisme di balik tuning (Ziegler-Nichols). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tuning (Ziegler-Nichols) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik tuning (Ziegler-Nichols). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ruang keadaan melengkapi fungsi transfer, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian mekanisme di balik tuning (Ziegler-Nichols). Pada akhir subbab, pembaca sanggup membedakan tuning (Ziegler-Nichols) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik tuning (Ziegler-Nichols).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik tuning (Ziegler-Nichols)</li>
    <li>Pokok kegagalan model tuning (Ziegler-Nichols) pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan tuning (Ziegler-Nichols) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan tuning (Ziegler-Nichols) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian mekanisme di balik tuning (Ziegler-Nichols). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning (Ziegler-Nichols) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai tuning (Ziegler-Nichols) dalam mekanisme di balik tuning (Ziegler-Nichols)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)") dan subbab berikutnya ("Pertanyaan terbuka terkait tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tuning (Ziegler-Nichols) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian mekanisme di balik tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait tuning (Ziegler-Nichols) dalam mekanisme di balik tuning (Ziegler-Nichols)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian mekanisme di balik tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang tuning (Ziegler-Nichols) dalam mekanisme di balik tuning (Ziegler-Nichols)</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait tuning (Ziegler-Nichols)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian mekanisme di balik tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols) dalam mekanisme di balik tuning (Ziegler-Nichols)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik tuning (Ziegler-Nichols) untuk dipakai pada bab berikutnya, "Studi kasus: bode plot shaping pada sistem nyata". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tuning (Ziegler-Nichols) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik tuning (Ziegler-Nichols). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompensator lead mendahului fasa; lag mengikutinya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Studi kasus: bode plot shaping pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian bode plot shaping dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar bode plot shaping; Mekanisme bode plot shaping langkah demi langkah; Pertanyaan terbuka terkait bode plot shaping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: bode plot shaping pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bode plot shaping dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian studi kasus: bode plot shaping pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bode plot shaping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bode plot shaping dalam studi kasus: bode plot shaping pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot shaping dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: bode plot shaping pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot shaping bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot shaping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: bode plot shaping pada sistem nyata diambil kasus yang memuat bode plot shaping, lalu bode plot shaping dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot shaping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot shaping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: bode plot shaping pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bode plot shaping meletakkan bekal bagi seluruh rangkaian studi kasus: bode plot shaping pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: bode plot shaping pada sistem nyata dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian studi kasus: bode plot shaping pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan bode plot shaping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: bode plot shaping pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: bode plot shaping pada sistem nyata</li>
    <li>Pokok hubungan dasar bode plot shaping pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot shaping dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: bode plot shaping pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot shaping bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot shaping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: bode plot shaping pada sistem nyata diambil kasus yang memuat bode plot shaping, lalu bode plot shaping dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot shaping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot shaping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: bode plot shaping pada sistem nyata. Ruang subbab sebelumnya ("Pengertian bode plot shaping dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme bode plot shaping langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bode plot shaping dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme bode plot shaping langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: bode plot shaping pada sistem nyata dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot shaping, kekeliruan khas pembaca adalah tertukar antara bode plot shaping dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme bode plot shaping langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian studi kasus: bode plot shaping pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bode plot shaping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bode plot shaping langkah demi langkah dalam studi kasus: bode plot shaping pada sistem nyata</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — bode plot shaping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: bode plot shaping pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: bode plot shaping pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bode plot shaping") dan subbab berikutnya ("Pertanyaan terbuka terkait bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bode plot shaping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: bode plot shaping pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompensator lead mendahului fasa; lag mengikutinya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian studi kasus: bode plot shaping pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot shaping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait bode plot shaping dalam studi kasus: bode plot shaping pada sistem nyata</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot shaping dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — bode plot shaping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: bode plot shaping pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot shaping bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot shaping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: bode plot shaping pada sistem nyata diambil kasus yang memuat bode plot shaping, lalu bode plot shaping dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot shaping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot shaping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: bode plot shaping pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme bode plot shaping langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme bode plot shaping langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: bode plot shaping pada sistem nyata dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian studi kasus: bode plot shaping pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan bode plot shaping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: bode plot shaping pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bode plot shaping dalam studi kasus: bode plot shaping pada sistem nyata</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (bode plot shaping) diurai lebih dulu, sebab kekeliruan pada studi kasus: bode plot shaping pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: bode plot shaping pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait bode plot shaping") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian studi kasus: bode plot shaping pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan bode plot shaping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: bode plot shaping pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bode plot shaping dalam studi kasus: bode plot shaping pada sistem nyata</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot shaping dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: bode plot shaping pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot shaping bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot shaping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: bode plot shaping pada sistem nyata diambil kasus yang memuat bode plot shaping, lalu bode plot shaping dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot shaping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot shaping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: bode plot shaping pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: bode plot shaping pada sistem nyata untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: bode plot shaping pada sistem nyata dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot shaping, kekeliruan khas pembaca adalah tertukar antara bode plot shaping dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme tuning (Ziegler-Nichols) langkah demi langkah; Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols); Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols); Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme tuning (Ziegler-Nichols) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tuning (Ziegler-Nichols) langkah demi langkah dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tuning (Ziegler-Nichols) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tuning (Ziegler-Nichols), kekeliruan khas pembaca adalah tertukar antara tuning (Ziegler-Nichols) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning (Ziegler-Nichols) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols)</li>
    <li>Pokok kegagalan model tuning (Ziegler-Nichols) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme tuning (Ziegler-Nichols) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tuning (Ziegler-Nichols) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai tuning (Ziegler-Nichols) dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tuning (Ziegler-Nichols) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ruang keadaan melengkapi fungsi transfer); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Pada akhir subbab, pembaca sanggup membedakan tuning (Ziegler-Nichols) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang tuning (Ziegler-Nichols) dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols) dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)") dan subbab berikutnya ("Sintesis sementara mengenai tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tuning (Ziegler-Nichols), kekeliruan khas pembaca adalah tertukar antara tuning (Ziegler-Nichols) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai tuning (Ziegler-Nichols) dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami tuning (Ziegler-Nichols) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini; Mekanisme PID controller (proportional, integral, derivative) langkah demi langkah; Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative); Pertanyaan terbuka terkait PID controller (proportional, integral, derivative). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID controller (proportional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PID controller (proportional dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID controller (proportional, integral, derivative) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID controller (proportional, integral, derivative) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID controller (proportional, integral, derivative) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) diambil kasus yang memuat PID controller (proportional, lalu PID controller (proportional, integral, derivative) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID controller (proportional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID controller (proportional, integral, derivative) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Ruang subbab berikutnya ("Mekanisme PID controller (proportional, integral, derivative) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PID controller (proportional, integral, derivative) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Ke depan, hasilnya diteruskan ke "Mekanisme PID controller (proportional, integral, derivative) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme PID controller (proportional, integral, derivative) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID controller (proportional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PID controller (proportional dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PID controller (proportional, integral, derivative) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID controller (proportional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PID controller (proportional dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID controller (proportional, integral, derivative), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID controller (proportional, integral, derivative).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID controller (proportional, integral, derivative), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) yang memuat PID controller (proportional: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada PID controller (proportional, integral, derivative) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID controller (proportional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID controller (proportional, integral, derivative), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Mekanisme PID controller (proportional, integral, derivative) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PID controller (proportional, integral, derivative) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PID controller (proportional, integral, derivative) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID controller (proportional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PID controller (proportional dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID controller (proportional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PID controller (proportional dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID controller (proportional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PID controller (proportional dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID controller (proportional, integral, derivative) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID controller (proportional, integral, derivative) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID controller (proportional, integral, derivative) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) diambil kasus yang memuat PID controller (proportional, lalu PID controller (proportional, integral, derivative) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID controller (proportional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID controller (proportional, integral, derivative) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Sintesis sementara mengenai PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PID controller (proportional, integral, derivative), kekeliruan khas pembaca adalah tertukar antara PID controller (proportional dan integral, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID controller (proportional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PID controller (proportional dalam perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID controller (proportional, integral, derivative) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — PID controller (proportional; integral; derivative) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID controller (proportional, integral, derivative) bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID controller (proportional, integral, derivative) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) diambil kasus yang memuat PID controller (proportional, lalu PID controller (proportional, integral, derivative) dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID controller (proportional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID controller (proportional, integral, derivative) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) untuk dipakai pada bab berikutnya, "Studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami PID controller (proportional, integral, derivative) dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini; Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative); Pertanyaan terbuka terkait PID controller (proportional, integral, derivative); Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID controller (proportional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PID controller (proportional dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PID controller (proportional, integral, derivative) meletakkan bekal bagi seluruh rangkaian studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID controller (proportional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PID controller (proportional dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID controller (proportional, integral, derivative) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID controller (proportional, integral, derivative) bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID controller (proportional, integral, derivative) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata diambil kasus yang memuat PID controller (proportional, lalu PID controller (proportional, integral, derivative) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID controller (proportional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID controller (proportional, integral, derivative) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Ruang subbab sebelumnya ("Pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PID controller (proportional, integral, derivative), kekeliruan khas pembaca adalah tertukar antara PID controller (proportional dan integral, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID controller (proportional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PID controller (proportional dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID controller (proportional, integral, derivative), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID controller (proportional, integral, derivative).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID controller (proportional, integral, derivative), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata yang memuat PID controller (proportional: diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada PID controller (proportional, integral, derivative) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID controller (proportional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID controller (proportional, integral, derivative), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID controller (proportional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PID controller (proportional dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — PID controller (proportional; integral; derivative) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PID controller (proportional, integral, derivative) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompensator lead mendahului fasa; lag mengikutinya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan PID controller (proportional dari integral dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PID controller (proportional dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID controller (proportional, integral, derivative) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID controller (proportional, integral, derivative) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID controller (proportional, integral, derivative) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata diambil kasus yang memuat PID controller (proportional, lalu PID controller (proportional, integral, derivative) dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID controller (proportional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID controller (proportional, integral, derivative) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Sintesis sementara mengenai PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID controller (proportional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PID controller (proportional dalam studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: PID controller (proportional, integral, derivative) pada sistem nyata untuk dipakai pada bab berikutnya, "Bukti dan data mengenai bode plot shaping". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bukti dan data mengenai bode plot shaping</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui penerapan bode plot shaping pada kasus nyata; Salah tafsir yang lazim mengenai bode plot shaping; Sejarah singkat pemahaman tentang bode plot shaping; Teknik pengukuran yang terkait dengan bode plot shaping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai bode plot shaping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan bode plot shaping pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian bukti dan data mengenai bode plot shaping. Pada akhir subbab, pembaca sanggup membedakan bode plot shaping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai bode plot shaping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan bode plot shaping pada kasus nyata dalam bukti dan data mengenai bode plot shaping</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bode plot shaping, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — bode plot shaping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai bode plot shaping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bode plot shaping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bode plot shaping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai bode plot shaping yang memuat bode plot shaping: diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada bode plot shaping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bode plot shaping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bode plot shaping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai bode plot shaping. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bode plot shaping meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai bode plot shaping. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bode plot shaping ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian bukti dan data mengenai bode plot shaping. Pada akhir subbab, pembaca sanggup membedakan bode plot shaping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai bode plot shaping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai bode plot shaping dalam bukti dan data mengenai bode plot shaping</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bode plot shaping, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bode plot shaping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bode plot shaping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai bode plot shaping yang memuat bode plot shaping: diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada bode plot shaping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bode plot shaping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bode plot shaping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai bode plot shaping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan bode plot shaping pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan bode plot shaping pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bode plot shaping ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ruang keadaan melengkapi fungsi transfer); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian bukti dan data mengenai bode plot shaping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot shaping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bode plot shaping dalam bukti dan data mengenai bode plot shaping</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bode plot shaping, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Unsur istilah yang menyusunnya (bode plot shaping) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai bode plot shaping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bode plot shaping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bode plot shaping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai bode plot shaping yang memuat bode plot shaping: diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada bode plot shaping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bode plot shaping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bode plot shaping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai bode plot shaping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai bode plot shaping") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian bukti dan data mengenai bode plot shaping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot shaping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bode plot shaping dalam bukti dan data mengenai bode plot shaping</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bode plot shaping, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bode plot shaping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bode plot shaping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai bode plot shaping yang memuat bode plot shaping: diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada bode plot shaping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bode plot shaping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bode plot shaping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai bode plot shaping. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bode plot shaping") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bode plot shaping ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer loop tertutup G/(1+GH)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian bukti dan data mengenai bode plot shaping. Pada akhir subbab, pembaca sanggup membedakan bode plot shaping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai bode plot shaping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam bode plot shaping dalam bukti dan data mengenai bode plot shaping</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai bode plot shaping. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai bode plot shaping untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang bode plot shaping". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Batas keabsahan uraian tentang bode plot shaping</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar bode plot shaping; Mekanisme bode plot shaping langkah demi langkah; Bukti, data, dan contoh pendukung bode plot shaping; Penerapan bode plot shaping pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang bode plot shaping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian batas keabsahan uraian tentang bode plot shaping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bode plot shaping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang bode plot shaping</li>
    <li>Pokok hubungan dasar bode plot shaping pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — bode plot shaping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang bode plot shaping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang bode plot shaping. Ruang subbab berikutnya ("Mekanisme bode plot shaping langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bode plot shaping meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang bode plot shaping. Ke depan, hasilnya diteruskan ke "Mekanisme bode plot shaping langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bode plot shaping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang bode plot shaping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme bode plot shaping langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian batas keabsahan uraian tentang bode plot shaping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot shaping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bode plot shaping langkah demi langkah dalam batas keabsahan uraian tentang bode plot shaping</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang bode plot shaping. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bode plot shaping") dan subbab berikutnya ("Bukti, data, dan contoh pendukung bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bode plot shaping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang bode plot shaping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi transfer loop tertutup G/(1+GH), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian batas keabsahan uraian tentang bode plot shaping. Pada akhir subbab, pembaca sanggup membedakan bode plot shaping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang bode plot shaping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang bode plot shaping</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung bode plot shaping pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang bode plot shaping. Ruang subbab sebelumnya ("Mekanisme bode plot shaping langkah demi langkah") dan subbab berikutnya ("Penerapan bode plot shaping pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme bode plot shaping langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan bode plot shaping pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan bode plot shaping pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian batas keabsahan uraian tentang bode plot shaping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot shaping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan bode plot shaping pada kasus nyata dalam batas keabsahan uraian tentang bode plot shaping</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang bode plot shaping. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung bode plot shaping") dan subbab berikutnya ("Salah tafsir yang lazim mengenai bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bode plot shaping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang bode plot shaping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian batas keabsahan uraian tentang bode plot shaping. Pada akhir subbab, pembaca sanggup membedakan bode plot shaping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang bode plot shaping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai bode plot shaping dalam batas keabsahan uraian tentang bode plot shaping</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot shaping dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot shaping bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot shaping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang bode plot shaping diambil kasus yang memuat bode plot shaping, lalu bode plot shaping dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot shaping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot shaping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang bode plot shaping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan bode plot shaping pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan bode plot shaping pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang bode plot shaping dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot shaping, kekeliruan khas pembaca adalah tertukar antara bode plot shaping dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian batas keabsahan uraian tentang bode plot shaping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bode plot shaping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bode plot shaping dalam batas keabsahan uraian tentang bode plot shaping</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot shaping dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot shaping bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot shaping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang bode plot shaping diambil kasus yang memuat bode plot shaping, lalu bode plot shaping dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot shaping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot shaping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang bode plot shaping. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang bode plot shaping untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar bode plot shaping". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang bode plot shaping dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot shaping, kekeliruan khas pembaca adalah tertukar antara bode plot shaping dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pertanyaan terbuka seputar bode plot shaping</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian bode plot shaping dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar bode plot shaping; Mekanisme bode plot shaping langkah demi langkah; Bukti, data, dan contoh pendukung bode plot shaping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar bode plot shaping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bode plot shaping dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian pertanyaan terbuka seputar bode plot shaping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bode plot shaping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bode plot shaping dalam pertanyaan terbuka seputar bode plot shaping</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar bode plot shaping. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bode plot shaping meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar bode plot shaping. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian pertanyaan terbuka seputar bode plot shaping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bode plot shaping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar bode plot shaping</li>
    <li>Pokok hubungan dasar bode plot shaping pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar bode plot shaping. Ruang subbab sebelumnya ("Pengertian bode plot shaping dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme bode plot shaping langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bode plot shaping dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme bode plot shaping langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bode plot shaping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar bode plot shaping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Nyquist: Z = N + P mengelilingi titik -1+j0, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme bode plot shaping langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian pertanyaan terbuka seputar bode plot shaping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bode plot shaping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bode plot shaping langkah demi langkah dalam pertanyaan terbuka seputar bode plot shaping</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (bode plot shaping) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar bode plot shaping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar bode plot shaping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bode plot shaping") dan subbab berikutnya ("Bukti, data, dan contoh pendukung bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bode plot shaping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar bode plot shaping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian pertanyaan terbuka seputar bode plot shaping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot shaping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar bode plot shaping</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung bode plot shaping pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot shaping dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (bode plot shaping) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar bode plot shaping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot shaping bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot shaping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar bode plot shaping diambil kasus yang memuat bode plot shaping, lalu bode plot shaping dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot shaping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot shaping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar bode plot shaping. Ruang subbab sebelumnya ("Mekanisme bode plot shaping langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme bode plot shaping langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar bode plot shaping dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian pertanyaan terbuka seputar bode plot shaping. Pada akhir subbab, pembaca sanggup membedakan bode plot shaping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar bode plot shaping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bode plot shaping dalam pertanyaan terbuka seputar bode plot shaping</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bode plot shaping, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (bode plot shaping) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar bode plot shaping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bode plot shaping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bode plot shaping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar bode plot shaping yang memuat bode plot shaping: diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada bode plot shaping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bode plot shaping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bode plot shaping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar bode plot shaping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung bode plot shaping") dan subbab berikutnya ("Sintesis sementara mengenai bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bode plot shaping ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer loop tertutup G/(1+GH)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian pertanyaan terbuka seputar bode plot shaping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bode plot shaping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai bode plot shaping dalam pertanyaan terbuka seputar bode plot shaping</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot shaping dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot shaping bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot shaping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar bode plot shaping diambil kasus yang memuat bode plot shaping, lalu bode plot shaping dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot shaping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot shaping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar bode plot shaping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar bode plot shaping untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada tuning (Ziegler-Nichols)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar bode plot shaping dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Besaran dan hubungan kunci pada tuning (Ziegler-Nichols)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini; Penerapan tuning (Ziegler-Nichols) pada kasus nyata; Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols); Pertanyaan terbuka terkait tuning (Ziegler-Nichols). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada tuning (Ziegler-Nichols) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Pada akhir subbab, pembaca sanggup membedakan tuning (Ziegler-Nichols) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian tuning (Ziegler-Nichols) dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Ruang subbab berikutnya ("Penerapan tuning (Ziegler-Nichols) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tuning (Ziegler-Nichols) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Ke depan, hasilnya diteruskan ke "Penerapan tuning (Ziegler-Nichols) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan tuning (Ziegler-Nichols) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan tuning (Ziegler-Nichols) pada kasus nyata dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada tuning (Ziegler-Nichols) dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tuning (Ziegler-Nichols), kekeliruan khas pembaca adalah tertukar antara tuning (Ziegler-Nichols) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning (Ziegler-Nichols) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai tuning (Ziegler-Nichols) dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan tuning (Ziegler-Nichols) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan tuning (Ziegler-Nichols) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada tuning (Ziegler-Nichols) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tuning (Ziegler-Nichols), kekeliruan khas pembaca adalah tertukar antara tuning (Ziegler-Nichols) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Pada akhir subbab, pembaca sanggup membedakan tuning (Ziegler-Nichols) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait tuning (Ziegler-Nichols) dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang tuning (Ziegler-Nichols) dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols)</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait tuning (Ziegler-Nichols)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada tuning (Ziegler-Nichols) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning (Ziegler-Nichols) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols) dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols)</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada tuning (Ziegler-Nichols) untuk dipakai pada bab berikutnya, "Tuning (Ziegler-Nichols)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada tuning (Ziegler-Nichols) dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tuning (Ziegler-Nichols), kekeliruan khas pembaca adalah tertukar antara tuning (Ziegler-Nichols) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tuning (Ziegler-Nichols)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar tuning (Ziegler-Nichols); Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols); Pertanyaan terbuka terkait tuning (Ziegler-Nichols); Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan tuning (Ziegler-Nichols) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam tuning (Ziegler-Nichols)</li>
    <li>Pokok hubungan dasar tuning (Ziegler-Nichols) pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tuning (Ziegler-Nichols). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tuning (Ziegler-Nichols) meletakkan bekal bagi seluruh rangkaian tuning (Ziegler-Nichols). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tuning (Ziegler-Nichols) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ruang keadaan melengkapi fungsi transfer); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam tuning (Ziegler-Nichols)</li>
    <li>Pokok kegagalan model tuning (Ziegler-Nichols) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)") dan subbab berikutnya ("Pertanyaan terbuka terkait tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan tuning (Ziegler-Nichols) dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian tuning (Ziegler-Nichols). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning (Ziegler-Nichols) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait tuning (Ziegler-Nichols) dalam tuning (Ziegler-Nichols)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan tuning (Ziegler-Nichols) dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols) dalam tuning (Ziegler-Nichols)</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait tuning (Ziegler-Nichols)") dan subbab berikutnya ("Sintesis sementara mengenai tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tuning (Ziegler-Nichols) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Nyquist: Z = N + P mengelilingi titik -1+j0); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian tuning (Ziegler-Nichols). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning (Ziegler-Nichols) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai tuning (Ziegler-Nichols) dalam tuning (Ziegler-Nichols)</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal tuning (Ziegler-Nichols) untuk dipakai pada bab berikutnya, "Teknik analisis terkait bode plot shaping". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Teknik analisis terkait bode plot shaping</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian bode plot shaping dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar bode plot shaping; Mekanisme bode plot shaping langkah demi langkah; Bukti, data, dan contoh pendukung bode plot shaping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait bode plot shaping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bode plot shaping dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian teknik analisis terkait bode plot shaping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot shaping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bode plot shaping dalam teknik analisis terkait bode plot shaping</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bode plot shaping, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bode plot shaping.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bode plot shaping, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait bode plot shaping yang memuat bode plot shaping: diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada bode plot shaping baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bode plot shaping diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bode plot shaping, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait bode plot shaping. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bode plot shaping meletakkan bekal bagi seluruh rangkaian teknik analisis terkait bode plot shaping. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian teknik analisis terkait bode plot shaping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot shaping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait bode plot shaping</li>
    <li>Pokok hubungan dasar bode plot shaping pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — bode plot shaping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait bode plot shaping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait bode plot shaping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian bode plot shaping dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme bode plot shaping langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bode plot shaping dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme bode plot shaping langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bode plot shaping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait bode plot shaping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Nyquist: Z = N + P mengelilingi titik -1+j0, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme bode plot shaping langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian teknik analisis terkait bode plot shaping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok bode plot shaping tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bode plot shaping langkah demi langkah dalam teknik analisis terkait bode plot shaping</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait bode plot shaping. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bode plot shaping") dan subbab berikutnya ("Bukti, data, dan contoh pendukung bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bode plot shaping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait bode plot shaping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian teknik analisis terkait bode plot shaping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bode plot shaping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait bode plot shaping</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung bode plot shaping pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot shaping dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — bode plot shaping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait bode plot shaping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot shaping bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot shaping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait bode plot shaping diambil kasus yang memuat bode plot shaping, lalu bode plot shaping dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot shaping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot shaping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait bode plot shaping. Ruang subbab sebelumnya ("Mekanisme bode plot shaping langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme bode plot shaping langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait bode plot shaping dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian teknik analisis terkait bode plot shaping. Pada akhir subbab, pembaca sanggup membedakan bode plot shaping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait bode plot shaping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait bode plot shaping</li>
    <li>Pokok kegagalan model bode plot shaping pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — bode plot shaping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait bode plot shaping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait bode plot shaping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung bode plot shaping") dan subbab berikutnya ("Pertanyaan terbuka terkait bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian teknik analisis terkait bode plot shaping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bode plot shaping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait bode plot shaping dalam teknik analisis terkait bode plot shaping</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (bode plot shaping) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait bode plot shaping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait bode plot shaping. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait bode plot shaping untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang PID controller (proportional, integral, derivative)". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Salah tafsir yang lazim tentang PID controller (proportional, integral, derivative)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative); Batas keabsahan dan kegagalan model PID controller (proportional, integral, derivative); Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative); Pertanyaan terbuka terkait PID controller (proportional, integral, derivative). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang PID controller (proportional, integral, derivative) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian salah tafsir yang lazim tentang PID controller (proportional, integral, derivative). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID controller (proportional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang PID controller (proportional, integral, derivative)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PID controller (proportional pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — PID controller (proportional; integral; derivative) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang PID controller (proportional, integral, derivative), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang PID controller (proportional, integral, derivative). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PID controller (proportional, integral, derivative) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang PID controller (proportional, integral, derivative). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian salah tafsir yang lazim tentang PID controller (proportional, integral, derivative). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID controller (proportional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang PID controller (proportional, integral, derivative)</li>
    <li>Pokok kegagalan model PID controller (proportional pada subbab ini</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang PID controller (proportional, integral, derivative) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian salah tafsir yang lazim tentang PID controller (proportional, integral, derivative). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID controller (proportional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PID controller (proportional dalam salah tafsir yang lazim tentang PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID controller (proportional, integral, derivative), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang PID controller (proportional, integral, derivative) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID controller (proportional, integral, derivative).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID controller (proportional, integral, derivative), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang PID controller (proportional, integral, derivative) yang memuat PID controller (proportional: diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada PID controller (proportional, integral, derivative) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID controller (proportional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID controller (proportional, integral, derivative), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang PID controller (proportional, integral, derivative) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PID controller (proportional, integral, derivative) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kompensator lead mendahului fasa; lag mengikutinya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian salah tafsir yang lazim tentang PID controller (proportional, integral, derivative). Pada akhir subbab, pembaca sanggup membedakan PID controller (proportional dari integral dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang PID controller (proportional, integral, derivative).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PID controller (proportional dalam salah tafsir yang lazim tentang PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID controller (proportional, integral, derivative), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang PID controller (proportional, integral, derivative) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID controller (proportional, integral, derivative).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID controller (proportional, integral, derivative), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang PID controller (proportional, integral, derivative) yang memuat PID controller (proportional: diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada PID controller (proportional, integral, derivative) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID controller (proportional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID controller (proportional, integral, derivative), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian salah tafsir yang lazim tentang PID controller (proportional, integral, derivative). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID controller (proportional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan PID controller (proportional dalam salah tafsir yang lazim tentang PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang PID controller (proportional, integral, derivative) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang PID controller (proportional, integral, derivative) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Sintesis sementara mengenai PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada PID controller (proportional, integral, derivative) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang PID controller (proportional, integral, derivative). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ruang keadaan melengkapi fungsi transfer, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian salah tafsir yang lazim tentang PID controller (proportional, integral, derivative). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID controller (proportional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PID controller (proportional dalam salah tafsir yang lazim tentang PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID controller (proportional, integral, derivative), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — PID controller (proportional; integral; derivative) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang PID controller (proportional, integral, derivative), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID controller (proportional, integral, derivative).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID controller (proportional, integral, derivative), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang PID controller (proportional, integral, derivative) yang memuat PID controller (proportional: diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada PID controller (proportional, integral, derivative) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID controller (proportional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID controller (proportional, integral, derivative), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang PID controller (proportional, integral, derivative) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang lead/lag/lead-lag compensator". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Salah tafsir yang lazim tentang lead/lag/lead-lag compensator</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme lead/lag/lead-lag compensator langkah demi langkah; Bukti, data, dan contoh pendukung lead/lag/lead-lag compensator; Batas keabsahan dan kegagalan model lead/lag/lead-lag compensator; Salah tafsir yang lazim mengenai lead/lag/lead-lag compensator. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang lead/lag/lead-lag compensator sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme lead/lag/lead-lag compensator langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lead/lag/lead-lag compensator secara tepat dalam rangkaian salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lead/lag/lead-lag compensator — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme lead/lag/lead-lag compensator langkah demi langkah dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lead/lag/lead-lag compensator, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — lead/lag/lead-lag compensator — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang lead/lag/lead-lag compensator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lead/lag/lead-lag compensator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lead/lag/lead-lag compensator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang lead/lag/lead-lag compensator yang memuat lead/lag/lead-lag compensator: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada lead/lag/lead-lag compensator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lead/lag/lead-lag compensator diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lead/lag/lead-lag compensator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung lead/lag/lead-lag compensator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, lead/lag/lead-lag compensator meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung lead/lag/lead-lag compensator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada lead/lag/lead-lag compensator ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Nyquist: Z = N + P mengelilingi titik -1+j0); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung lead/lag/lead-lag compensator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lead/lag/lead-lag compensator secara tepat dalam rangkaian salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lead/lag/lead-lag compensator — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung lead/lag/lead-lag compensator pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lead/lag/lead-lag compensator dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — lead/lag/lead-lag compensator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lead/lag/lead-lag compensator bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lead/lag/lead-lag compensator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang lead/lag/lead-lag compensator diambil kasus yang memuat lead/lag/lead-lag compensator, lalu lead/lag/lead-lag compensator dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lead/lag/lead-lag compensator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lead/lag/lead-lag compensator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Ruang subbab sebelumnya ("Mekanisme lead/lag/lead-lag compensator langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model lead/lag/lead-lag compensator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme lead/lag/lead-lag compensator langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, lead/lag/lead-lag compensator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model lead/lag/lead-lag compensator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang lead/lag/lead-lag compensator dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model lead/lag/lead-lag compensator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lead/lag/lead-lag compensator secara tepat dalam rangkaian salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil lead/lag/lead-lag compensator dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator</li>
    <li>Pokok kegagalan model lead/lag/lead-lag compensator pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: lead/lag/lead-lag compensator dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (lead/lag/lead-lag compensator) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang lead/lag/lead-lag compensator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada lead/lag/lead-lag compensator bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal lead/lag/lead-lag compensator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang lead/lag/lead-lag compensator diambil kasus yang memuat lead/lag/lead-lag compensator, lalu lead/lag/lead-lag compensator dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data lead/lag/lead-lag compensator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga lead/lag/lead-lag compensator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung lead/lag/lead-lag compensator") dan subbab berikutnya ("Salah tafsir yang lazim mengenai lead/lag/lead-lag compensator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung lead/lag/lead-lag compensator" sebagai bekal masuk; tanpa bekal itu, lead/lag/lead-lag compensator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai lead/lag/lead-lag compensator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang lead/lag/lead-lag compensator dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai lead/lag/lead-lag compensator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lead/lag/lead-lag compensator secara tepat dalam rangkaian salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lead/lag/lead-lag compensator — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai lead/lag/lead-lag compensator dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lead/lag/lead-lag compensator, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — lead/lag/lead-lag compensator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lead/lag/lead-lag compensator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lead/lag/lead-lag compensator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang lead/lag/lead-lag compensator yang memuat lead/lag/lead-lag compensator: diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada lead/lag/lead-lag compensator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lead/lag/lead-lag compensator diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lead/lag/lead-lag compensator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model lead/lag/lead-lag compensator") dan subbab berikutnya ("Pertanyaan terbuka terkait lead/lag/lead-lag compensator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model lead/lag/lead-lag compensator" sebagai bekal masuk; tanpa bekal itu, lead/lag/lead-lag compensator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait lead/lag/lead-lag compensator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada lead/lag/lead-lag compensator ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Nyquist: Z = N + P mengelilingi titik -1+j0); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait lead/lag/lead-lag compensator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lead/lag/lead-lag compensator secara tepat dalam rangkaian salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil lead/lag/lead-lag compensator dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait lead/lag/lead-lag compensator dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lead/lag/lead-lag compensator sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — lead/lag/lead-lag compensator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lead/lag/lead-lag compensator diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lead/lag/lead-lag compensator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lead/lag/lead-lag compensator dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada lead/lag/lead-lag compensator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lead/lag/lead-lag compensator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lead/lag/lead-lag compensator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang lead/lag/lead-lag compensator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai lead/lag/lead-lag compensator") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam lead/lag/lead-lag compensator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai lead/lag/lead-lag compensator" sebagai bekal masuk; tanpa bekal itu, lead/lag/lead-lag compensator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam lead/lag/lead-lag compensator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lead/lag/lead-lag compensator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam lead/lag/lead-lag compensator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lead/lag/lead-lag compensator secara tepat dalam rangkaian salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok lead/lag/lead-lag compensator tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam lead/lag/lead-lag compensator dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti lead/lag/lead-lag compensator sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — lead/lag/lead-lag compensator — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang lead/lag/lead-lag compensator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur lead/lag/lead-lag compensator diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi lead/lag/lead-lag compensator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus lead/lag/lead-lag compensator dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada lead/lag/lead-lag compensator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data lead/lag/lead-lag compensator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang lead/lag/lead-lag compensator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait lead/lag/lead-lag compensator") dan subbab berikutnya ("Sintesis sementara mengenai lead/lag/lead-lag compensator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait lead/lag/lead-lag compensator" sebagai bekal masuk; tanpa bekal itu, lead/lag/lead-lag compensator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai lead/lag/lead-lag compensator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil lead/lag/lead-lag compensator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai lead/lag/lead-lag compensator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan lead/lag/lead-lag compensator secara tepat dalam rangkaian salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai lead/lag/lead-lag compensator — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai lead/lag/lead-lag compensator dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah lead/lag/lead-lag compensator, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — lead/lag/lead-lag compensator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang lead/lag/lead-lag compensator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks lead/lag/lead-lag compensator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada lead/lag/lead-lag compensator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang lead/lag/lead-lag compensator yang memuat lead/lag/lead-lag compensator: diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada lead/lag/lead-lag compensator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada lead/lag/lead-lag compensator diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada lead/lag/lead-lag compensator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang lead/lag/lead-lag compensator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam lead/lag/lead-lag compensator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam lead/lag/lead-lag compensator" sebagai bekal masuk; tanpa bekal itu, lead/lag/lead-lag compensator kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang lead/lag/lead-lag compensator untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols); Mekanisme tuning (Ziegler-Nichols) langkah demi langkah; Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian tuning (Ziegler-Nichols) dalam sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tuning (Ziegler-Nichols) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols)</li>
    <li>Pokok hubungan dasar tuning (Ziegler-Nichols) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme tuning (Ziegler-Nichols) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme tuning (Ziegler-Nichols) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tuning (Ziegler-Nichols) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ruang keadaan melengkapi fungsi transfer, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme tuning (Ziegler-Nichols) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tuning (Ziegler-Nichols) langkah demi langkah dalam sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tuning (Ziegler-Nichols) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer loop tertutup G/(1+GH)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung tuning (Ziegler-Nichols) pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme tuning (Ziegler-Nichols) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tuning (Ziegler-Nichols) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols)</li>
    <li>Pokok kegagalan model tuning (Ziegler-Nichols) pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)") dan subbab berikutnya ("Pertanyaan terbuka terkait tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait tuning (Ziegler-Nichols) dalam sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang tuning (Ziegler-Nichols)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang tuning (Ziegler-Nichols) dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Batas keabsahan uraian tentang tuning (Ziegler-Nichols)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini; Mekanisme tuning (Ziegler-Nichols) langkah demi langkah; Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols); Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang tuning (Ziegler-Nichols) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian batas keabsahan uraian tentang tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian tuning (Ziegler-Nichols) dalam batas keabsahan uraian tentang tuning (Ziegler-Nichols)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang tuning (Ziegler-Nichols). Ruang subbab berikutnya ("Mekanisme tuning (Ziegler-Nichols) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tuning (Ziegler-Nichols) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang tuning (Ziegler-Nichols). Ke depan, hasilnya diteruskan ke "Mekanisme tuning (Ziegler-Nichols) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme tuning (Ziegler-Nichols) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian batas keabsahan uraian tentang tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tuning (Ziegler-Nichols) langkah demi langkah dalam batas keabsahan uraian tentang tuning (Ziegler-Nichols)</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang tuning (Ziegler-Nichols) dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tuning (Ziegler-Nichols), kekeliruan khas pembaca adalah tertukar antara tuning (Ziegler-Nichols) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian batas keabsahan uraian tentang tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang tuning (Ziegler-Nichols)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung tuning (Ziegler-Nichols) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme tuning (Ziegler-Nichols) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tuning (Ziegler-Nichols) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian batas keabsahan uraian tentang tuning (Ziegler-Nichols). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning (Ziegler-Nichols) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai tuning (Ziegler-Nichols) dalam batas keabsahan uraian tentang tuning (Ziegler-Nichols)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)") dan subbab berikutnya ("Pertanyaan terbuka terkait tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kompensator lead mendahului fasa; lag mengikutinya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tuning (Ziegler-Nichols) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian batas keabsahan uraian tentang tuning (Ziegler-Nichols). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning (Ziegler-Nichols) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait tuning (Ziegler-Nichols) dalam batas keabsahan uraian tentang tuning (Ziegler-Nichols)</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian batas keabsahan uraian tentang tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols) dalam batas keabsahan uraian tentang tuning (Ziegler-Nichols)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem Nyquist: Z = N + P mengelilingi titik -1+j0 diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait tuning (Ziegler-Nichols)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tuning (Ziegler-Nichols) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kompensator lead mendahului fasa; lag mengikutinya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian batas keabsahan uraian tentang tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam tuning (Ziegler-Nichols) dalam batas keabsahan uraian tentang tuning (Ziegler-Nichols)</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang tuning (Ziegler-Nichols) untuk dipakai pada bab berikutnya, "Pendalaman: PID controller (proportional, integral, derivative)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang tuning (Ziegler-Nichols) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pendalaman: PID controller (proportional, integral, derivative)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar PID controller (proportional, integral, derivative); Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative); Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: PID controller (proportional, integral, derivative) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian pendalaman: PID controller (proportional, integral, derivative). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID controller (proportional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PID controller (proportional dalam pendalaman: PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — PID controller (proportional; integral; derivative) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: PID controller (proportional, integral, derivative), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: PID controller (proportional, integral, derivative). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PID controller (proportional, integral, derivative) meletakkan bekal bagi seluruh rangkaian pendalaman: PID controller (proportional, integral, derivative). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian pendalaman: PID controller (proportional, integral, derivative). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID controller (proportional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: PID controller (proportional, integral, derivative)</li>
    <li>Pokok hubungan dasar PID controller (proportional pada subbab ini</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID controller (proportional, integral, derivative) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: PID controller (proportional, integral, derivative). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID controller (proportional, integral, derivative) bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID controller (proportional, integral, derivative) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: PID controller (proportional, integral, derivative) diambil kasus yang memuat PID controller (proportional, lalu PID controller (proportional, integral, derivative) dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID controller (proportional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID controller (proportional, integral, derivative) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: PID controller (proportional, integral, derivative) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: PID controller (proportional, integral, derivative) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PID controller (proportional, integral, derivative), kekeliruan khas pembaca adalah tertukar antara PID controller (proportional dan integral, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian pendalaman: PID controller (proportional, integral, derivative). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID controller (proportional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: PID controller (proportional, integral, derivative)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PID controller (proportional pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: PID controller (proportional, integral, derivative). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian pendalaman: PID controller (proportional, integral, derivative). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID controller (proportional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PID controller (proportional dalam pendalaman: PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID controller (proportional, integral, derivative), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada pendalaman: PID controller (proportional, integral, derivative) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID controller (proportional, integral, derivative).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID controller (proportional, integral, derivative), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: PID controller (proportional, integral, derivative) yang memuat PID controller (proportional: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada PID controller (proportional, integral, derivative) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID controller (proportional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID controller (proportional, integral, derivative), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: PID controller (proportional, integral, derivative) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Sintesis sementara mengenai PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian pendalaman: PID controller (proportional, integral, derivative). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID controller (proportional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PID controller (proportional dalam pendalaman: PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID controller (proportional, integral, derivative) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: PID controller (proportional, integral, derivative). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID controller (proportional, integral, derivative) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID controller (proportional, integral, derivative) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: PID controller (proportional, integral, derivative) diambil kasus yang memuat PID controller (proportional, lalu PID controller (proportional, integral, derivative) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID controller (proportional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID controller (proportional, integral, derivative) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: PID controller (proportional, integral, derivative) untuk dipakai pada bab berikutnya, "Mekanisme di balik PID controller (proportional, integral, derivative)". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: PID controller (proportional, integral, derivative) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Mekanisme di balik PID controller (proportional, integral, derivative)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar PID controller (proportional, integral, derivative); Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative); Penerapan PID controller (proportional, integral, derivative) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik PID controller (proportional, integral, derivative) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian mekanisme di balik PID controller (proportional, integral, derivative). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID controller (proportional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian PID controller (proportional dalam mekanisme di balik PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik PID controller (proportional, integral, derivative). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik PID controller (proportional, integral, derivative) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PID controller (proportional, integral, derivative) meletakkan bekal bagi seluruh rangkaian mekanisme di balik PID controller (proportional, integral, derivative). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian mekanisme di balik PID controller (proportional, integral, derivative). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID controller (proportional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik PID controller (proportional, integral, derivative)</li>
    <li>Pokok hubungan dasar PID controller (proportional pada subbab ini</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID controller (proportional, integral, derivative) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — PID controller (proportional; integral; derivative) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik PID controller (proportional, integral, derivative), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID controller (proportional, integral, derivative) bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID controller (proportional, integral, derivative) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik PID controller (proportional, integral, derivative) diambil kasus yang memuat PID controller (proportional, lalu PID controller (proportional, integral, derivative) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID controller (proportional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID controller (proportional, integral, derivative) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian PID controller (proportional, integral, derivative) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik PID controller (proportional, integral, derivative) dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PID controller (proportional, integral, derivative), kekeliruan khas pembaca adalah tertukar antara PID controller (proportional dan integral, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian mekanisme di balik PID controller (proportional, integral, derivative). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID controller (proportional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik PID controller (proportional, integral, derivative)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PID controller (proportional pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik PID controller (proportional, integral, derivative) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Penerapan PID controller (proportional, integral, derivative) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan PID controller (proportional, integral, derivative) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan PID controller (proportional, integral, derivative) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian mekanisme di balik PID controller (proportional, integral, derivative). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID controller (proportional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan PID controller (proportional dalam mekanisme di balik PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID controller (proportional, integral, derivative), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik PID controller (proportional, integral, derivative). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID controller (proportional, integral, derivative).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID controller (proportional, integral, derivative), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik PID controller (proportional, integral, derivative) yang memuat PID controller (proportional: diketahui dan ditanyakan ditulis lebih dulu, pakem ruang keadaan melengkapi fungsi transfer diterapkan pada PID controller (proportional, integral, derivative) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID controller (proportional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID controller (proportional, integral, derivative), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada PID controller (proportional, integral, derivative) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Routh-Hurwitz membaca kestabilan tanpa memfaktorkan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian mekanisme di balik PID controller (proportional, integral, derivative). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID controller (proportional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik PID controller (proportional, integral, derivative)</li>
    <li>Pokok kegagalan model PID controller (proportional pada subbab ini</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik PID controller (proportional, integral, derivative). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Penerapan PID controller (proportional, integral, derivative) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan PID controller (proportional, integral, derivative) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian mekanisme di balik PID controller (proportional, integral, derivative). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID controller (proportional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait PID controller (proportional dalam mekanisme di balik PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah PID controller (proportional, integral, derivative), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik PID controller (proportional, integral, derivative) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks PID controller (proportional, integral, derivative).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada PID controller (proportional, integral, derivative), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik PID controller (proportional, integral, derivative) yang memuat PID controller (proportional: diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada PID controller (proportional, integral, derivative) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada PID controller (proportional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada PID controller (proportional, integral, derivative), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik PID controller (proportional, integral, derivative) untuk dipakai pada bab berikutnya, "Teknik analisis terkait tuning (Ziegler-Nichols)". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Teknik analisis terkait tuning (Ziegler-Nichols)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols); Mekanisme tuning (Ziegler-Nichols) langkah demi langkah; Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait tuning (Ziegler-Nichols) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian teknik analisis terkait tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian tuning (Ziegler-Nichols) dalam teknik analisis terkait tuning (Ziegler-Nichols)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait tuning (Ziegler-Nichols). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tuning (Ziegler-Nichols) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait tuning (Ziegler-Nichols). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait tuning (Ziegler-Nichols) dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian teknik analisis terkait tuning (Ziegler-Nichols). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning (Ziegler-Nichols) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait tuning (Ziegler-Nichols)</li>
    <li>Pokok hubungan dasar tuning (Ziegler-Nichols) pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme tuning (Ziegler-Nichols) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian tuning (Ziegler-Nichols) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme tuning (Ziegler-Nichols) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tuning (Ziegler-Nichols) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait tuning (Ziegler-Nichols). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kompensator lead mendahului fasa; lag mengikutinya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme tuning (Ziegler-Nichols) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian teknik analisis terkait tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme tuning (Ziegler-Nichols) langkah demi langkah dalam teknik analisis terkait tuning (Ziegler-Nichols)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Nyquist: Z = N + P mengelilingi titik -1+j0 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada tuning (Ziegler-Nichols) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kompensator lead mendahului fasa; lag mengikutinya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian teknik analisis terkait tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait tuning (Ziegler-Nichols)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung tuning (Ziegler-Nichols) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem fungsi transfer loop tertutup G/(1+GH) diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Mekanisme tuning (Ziegler-Nichols) langkah demi langkah") dan subbab berikutnya ("Penerapan tuning (Ziegler-Nichols) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme tuning (Ziegler-Nichols) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan tuning (Ziegler-Nichols) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan tuning (Ziegler-Nichols) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian teknik analisis terkait tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan tuning (Ziegler-Nichols) pada kasus nyata dalam teknik analisis terkait tuning (Ziegler-Nichols)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tuning (Ziegler-Nichols) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait tuning (Ziegler-Nichols). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian teknik analisis terkait tuning (Ziegler-Nichols). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning (Ziegler-Nichols) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai tuning (Ziegler-Nichols) dalam teknik analisis terkait tuning (Ziegler-Nichols)</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: Nyquist: Z = N + P mengelilingi titik -1+j0. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem ruang keadaan melengkapi fungsi transfer pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Penerapan tuning (Ziegler-Nichols) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan tuning (Ziegler-Nichols) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tuning (Ziegler-Nichols) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait tuning (Ziegler-Nichols). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Nyquist: Z = N + P mengelilingi titik -1+j0, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian teknik analisis terkait tuning (Ziegler-Nichols). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning (Ziegler-Nichols) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang tuning (Ziegler-Nichols) dalam teknik analisis terkait tuning (Ziegler-Nichols)</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Istilah penyusunnya — tuning (Ziegler-Nichols) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait tuning (Ziegler-Nichols). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem kompensator lead mendahului fasa; lag mengikutinya pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait tuning (Ziegler-Nichols) untuk dipakai pada bab berikutnya, "Model teoretis untuk PID controller (proportional, integral, derivative)". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Model teoretis untuk PID controller (proportional, integral, derivative)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme PID controller (proportional, integral, derivative) langkah demi langkah; Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative); Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative); Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk PID controller (proportional, integral, derivative) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme PID controller (proportional, integral, derivative) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian model teoretis untuk PID controller (proportional, integral, derivative). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID controller (proportional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme PID controller (proportional dalam model teoretis untuk PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID controller (proportional, integral, derivative) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — PID controller (proportional; integral; derivative) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk PID controller (proportional, integral, derivative), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID controller (proportional, integral, derivative) bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID controller (proportional, integral, derivative) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk PID controller (proportional, integral, derivative) diambil kasus yang memuat PID controller (proportional, lalu PID controller (proportional, integral, derivative) dikerjakan mengikuti pakem ruang keadaan melengkapi fungsi transfer sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID controller (proportional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID controller (proportional, integral, derivative) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk PID controller (proportional, integral, derivative) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, PID controller (proportional, integral, derivative) meletakkan bekal bagi seluruh rangkaian model teoretis untuk PID controller (proportional, integral, derivative). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk PID controller (proportional, integral, derivative) dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PID controller (proportional, integral, derivative), kekeliruan khas pembaca adalah tertukar antara PID controller (proportional dan integral, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian model teoretis untuk PID controller (proportional, integral, derivative). Pada akhir subbab, pembaca sanggup membedakan PID controller (proportional dari integral dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk PID controller (proportional, integral, derivative).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk PID controller (proportional, integral, derivative)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung PID controller (proportional pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk PID controller (proportional, integral, derivative). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem fungsi transfer loop tertutup G/(1+GH) pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Mekanisme PID controller (proportional, integral, derivative) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme PID controller (proportional, integral, derivative) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian model teoretis untuk PID controller (proportional, integral, derivative). Pada akhir subbab, pembaca sanggup membedakan PID controller (proportional dari integral dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk PID controller (proportional, integral, derivative).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai PID controller (proportional dalam model teoretis untuk PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID controller (proportional, integral, derivative) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — PID controller (proportional; integral; derivative) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk PID controller (proportional, integral, derivative), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID controller (proportional, integral, derivative) bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID controller (proportional, integral, derivative) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk PID controller (proportional, integral, derivative) diambil kasus yang memuat PID controller (proportional, lalu PID controller (proportional, integral, derivative) dikerjakan mengikuti pakem kompensator lead mendahului fasa; lag mengikutinya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID controller (proportional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID controller (proportional, integral, derivative) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk PID controller (proportional, integral, derivative) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk PID controller (proportional, integral, derivative) dengan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada PID controller (proportional, integral, derivative), kekeliruan khas pembaca adalah tertukar antara PID controller (proportional dan integral, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian model teoretis untuk PID controller (proportional, integral, derivative). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai PID controller (proportional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang PID controller (proportional dalam model teoretis untuk PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID controller (proportional, integral, derivative) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (PID controller (proportional; integral; derivative)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk PID controller (proportional, integral, derivative) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID controller (proportional, integral, derivative) bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID controller (proportional, integral, derivative) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk PID controller (proportional, integral, derivative) diambil kasus yang memuat PID controller (proportional, lalu PID controller (proportional, integral, derivative) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID controller (proportional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID controller (proportional, integral, derivative) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk PID controller (proportional, integral, derivative) dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian model teoretis untuk PID controller (proportional, integral, derivative). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil PID controller (proportional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam PID controller (proportional dalam model teoretis untuk PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: PID controller (proportional, integral, derivative) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Istilah penyusunnya — PID controller (proportional; integral; derivative) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk PID controller (proportional, integral, derivative). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada PID controller (proportional, integral, derivative) bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal PID controller (proportional, integral, derivative) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk PID controller (proportional, integral, derivative) diambil kasus yang memuat PID controller (proportional, lalu PID controller (proportional, integral, derivative) dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data PID controller (proportional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga PID controller (proportional, integral, derivative) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk PID controller (proportional, integral, derivative) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)") dan subbab berikutnya ("Sintesis sementara mengenai PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai PID controller (proportional, integral, derivative)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk PID controller (proportional, integral, derivative) dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai PID controller (proportional, integral, derivative)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan PID controller (proportional, integral, derivative) secara tepat dalam rangkaian model teoretis untuk PID controller (proportional, integral, derivative). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok PID controller (proportional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai PID controller (proportional dalam model teoretis untuk PID controller (proportional, integral, derivative)</li>
    <li>Pokok integral pada subbab ini</li>
    <li>Pokok derivative) pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti PID controller (proportional, integral, derivative) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Pembaca dikenalkan pada kosakata pokoknya — PID controller (proportional; integral; derivative) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk PID controller (proportional, integral, derivative), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur PID controller (proportional, integral, derivative) diringkas oleh pakem kelompok berikut: kompensator lead mendahului fasa; lag mengikutinya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi PID controller (proportional, integral, derivative) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus PID controller (proportional dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada PID controller (proportional, integral, derivative), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data PID controller (proportional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang PID controller (proportional, integral, derivative) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk PID controller (proportional, integral, derivative). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam PID controller (proportional, integral, derivative)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam PID controller (proportional, integral, derivative)" sebagai bekal masuk; tanpa bekal itu, PID controller (proportional, integral, derivative) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk PID controller (proportional, integral, derivative) untuk dipakai pada bab berikutnya, "Pendalaman: tuning (Ziegler-Nichols)". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Nyquist: Z = N + P mengelilingi titik -1+j0; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil PID controller (proportional, integral, derivative) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Pendalaman: tuning (Ziegler-Nichols)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung tuning (Ziegler-Nichols); Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols); Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols); Pertanyaan terbuka terkait tuning (Ziegler-Nichols). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: tuning (Ziegler-Nichols) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian pendalaman: tuning (Ziegler-Nichols). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil tuning (Ziegler-Nichols) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: tuning (Ziegler-Nichols)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung tuning (Ziegler-Nichols) pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: MATLAB/Simulink memodelkan dan mensimulasikan kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: tuning (Ziegler-Nichols). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, tuning (Ziegler-Nichols) meletakkan bekal bagi seluruh rangkaian pendalaman: tuning (Ziegler-Nichols). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: tuning (Ziegler-Nichols) dengan pakem kompensator lead mendahului fasa; lag mengikutinya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian pendalaman: tuning (Ziegler-Nichols). Pada akhir subbab, pembaca sanggup membedakan tuning (Ziegler-Nichols) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: tuning (Ziegler-Nichols).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: tuning (Ziegler-Nichols)</li>
    <li>Pokok kegagalan model tuning (Ziegler-Nichols) pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: tuning (Ziegler-Nichols) dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (tuning (Ziegler-Nichols)) diurai lebih dulu, sebab kekeliruan pada pendalaman: tuning (Ziegler-Nichols) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada tuning (Ziegler-Nichols) bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal tuning (Ziegler-Nichols) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: tuning (Ziegler-Nichols) diambil kasus yang memuat tuning (Ziegler-Nichols), lalu tuning (Ziegler-Nichols) dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data tuning (Ziegler-Nichols) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga tuning (Ziegler-Nichols) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: tuning (Ziegler-Nichols) dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian pendalaman: tuning (Ziegler-Nichols). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai tuning (Ziegler-Nichols) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai tuning (Ziegler-Nichols) dalam pendalaman: tuning (Ziegler-Nichols)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti tuning (Ziegler-Nichols) sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur tuning (Ziegler-Nichols) diringkas oleh pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi tuning (Ziegler-Nichols) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus tuning (Ziegler-Nichols) dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada tuning (Ziegler-Nichols), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data tuning (Ziegler-Nichols) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang tuning (Ziegler-Nichols) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)") dan subbab berikutnya ("Pertanyaan terbuka terkait tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil tuning (Ziegler-Nichols) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada tuning (Ziegler-Nichols) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: tuning (Ziegler-Nichols). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem fungsi transfer loop tertutup G/(1+GH), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian pendalaman: tuning (Ziegler-Nichols). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok tuning (Ziegler-Nichols) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait tuning (Ziegler-Nichols) dalam pendalaman: tuning (Ziegler-Nichols)</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: ruang keadaan melengkapi fungsi transfer. Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: tuning (Ziegler-Nichols). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam tuning (Ziegler-Nichols)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem fungsi transfer loop tertutup G/(1+GH) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam tuning (Ziegler-Nichols)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan tuning (Ziegler-Nichols) secara tepat dalam rangkaian pendalaman: tuning (Ziegler-Nichols). Pada akhir subbab, pembaca sanggup membedakan tuning (Ziegler-Nichols) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: tuning (Ziegler-Nichols).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam tuning (Ziegler-Nichols) dalam pendalaman: tuning (Ziegler-Nichols)</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah tuning (Ziegler-Nichols), dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Pembaca dikenalkan pada kosakata pokoknya — tuning (Ziegler-Nichols) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: tuning (Ziegler-Nichols), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks tuning (Ziegler-Nichols).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada tuning (Ziegler-Nichols), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: tuning (Ziegler-Nichols) yang memuat tuning (Ziegler-Nichols): diketahui dan ditanyakan ditulis lebih dulu, pakem kompensator lead mendahului fasa; lag mengikutinya diterapkan pada tuning (Ziegler-Nichols) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada tuning (Ziegler-Nichols) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada tuning (Ziegler-Nichols), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: tuning (Ziegler-Nichols) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait tuning (Ziegler-Nichols)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait tuning (Ziegler-Nichols)" sebagai bekal masuk; tanpa bekal itu, tuning (Ziegler-Nichols) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: tuning (Ziegler-Nichols) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada bode plot shaping". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem ruang keadaan melengkapi fungsi transfer dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Parameter penentu dan sensitivitasnya pada bode plot shaping</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui pengertian bode plot shaping dan kedudukannya dalam bab ini; Penerapan bode plot shaping pada kasus nyata; Batas keabsahan dan kegagalan model bode plot shaping; Salah tafsir yang lazim mengenai bode plot shaping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada bode plot shaping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bode plot shaping dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada bode plot shaping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot shaping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bode plot shaping dalam parameter penentu dan sensitivitasnya pada bode plot shaping</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; dimensi hitung terkait: Nyquist: Z = N + P mengelilingi titik -1+j0</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: fungsi transfer loop tertutup G/(1+GH). Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem Nyquist: Z = N + P mengelilingi titik -1+j0 pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada bode plot shaping. Ruang subbab berikutnya ("Penerapan bode plot shaping pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bode plot shaping meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada bode plot shaping. Ke depan, hasilnya diteruskan ke "Penerapan bode plot shaping pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan bode plot shaping pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada bode plot shaping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot shaping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan bode plot shaping pada kasus nyata dalam parameter penentu dan sensitivitasnya pada bode plot shaping</li>
    <li>Kerangka: Nyquist: Z = N + P mengelilingi titik -1+j0; kerangka kerja terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot shaping dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Istilah penyusunnya — bode plot shaping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada bode plot shaping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot shaping bertumpu pada pakem kelompok ini: kompensator lead mendahului fasa; lag mengikutinya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot shaping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada bode plot shaping diambil kasus yang memuat bode plot shaping, lalu bode plot shaping dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot shaping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot shaping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada bode plot shaping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian bode plot shaping dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian bode plot shaping dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada bode plot shaping dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot shaping, kekeliruan khas pembaca adalah tertukar antara bode plot shaping dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada bode plot shaping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bode plot shaping — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada bode plot shaping</li>
    <li>Pokok kegagalan model bode plot shaping pada subbab ini</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Pembaca dikenalkan pada kosakata pokoknya — bode plot shaping — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada bode plot shaping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada bode plot shaping. Ruang subbab sebelumnya ("Penerapan bode plot shaping pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan bode plot shaping pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kompensator lead mendahului fasa; lag mengikutinya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada bode plot shaping. Pada akhir subbab, pembaca sanggup membedakan bode plot shaping dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada bode plot shaping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai bode plot shaping dalam parameter penentu dan sensitivitasnya pada bode plot shaping</li>
    <li>Kerangka: ruang keadaan melengkapi fungsi transfer; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bode plot shaping sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: Nyquist: Z = N + P mengelilingi titik -1+j0. Istilah penyusunnya — bode plot shaping — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada bode plot shaping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bode plot shaping diringkas oleh pakem kelompok berikut: ruang keadaan melengkapi fungsi transfer. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bode plot shaping pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bode plot shaping dari awal sampai akhir: rumusan soal, penerapan pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali pada bode plot shaping, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bode plot shaping yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bode plot shaping dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada bode plot shaping. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bode plot shaping") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan bode plot shaping", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem fungsi transfer loop tertutup G/(1+GH); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bode plot shaping sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada bode plot shaping rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada bode plot shaping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ruang keadaan melengkapi fungsi transfer, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan bode plot shaping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bode plot shaping secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada bode plot shaping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bode plot shaping dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bode plot shaping dalam parameter penentu dan sensitivitasnya pada bode plot shaping</li>
    <li>Kerangka: fungsi transfer loop tertutup G/(1+GH); kerangka kerja terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bode plot shaping dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — MATLAB/Simulink memodelkan dan mensimulasikan kendali. Unsur istilah yang menyusunnya (bode plot shaping) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada bode plot shaping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bode plot shaping bertumpu pada pakem kelompok ini: ruang keadaan melengkapi fungsi transfer. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bode plot shaping dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada bode plot shaping diambil kasus yang memuat bode plot shaping, lalu bode plot shaping dikerjakan mengikuti pakem Nyquist: Z = N + P mengelilingi titik -1+j0 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bode plot shaping dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bode plot shaping harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada bode plot shaping. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai bode plot shaping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai bode plot shaping" sebagai bekal masuk; tanpa bekal itu, bode plot shaping kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada bode plot shaping untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada bode plot shaping dengan pakem fungsi transfer loop tertutup G/(1+GH); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada bode plot shaping, kekeliruan khas pembaca adalah tertukar antara bode plot shaping dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kompensator: PID dan Lead-Lag" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Rekayasa Sistem Kendali). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: Routh-Hurwitz membaca kestabilan tanpa memfaktorkan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag dengan pakem Nyquist: Z = N + P mengelilingi titik -1+j0; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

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
  <p>Di sini sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem ruang keadaan melengkapi fungsi transfer; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kompensator lead mendahului fasa; lag mengikutinya; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: Nyquist: Z = N + P mengelilingi titik -1+j0. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: kompensator lead mendahului fasa; lag mengikutinya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Rekayasa Sistem Kendali: kompensator lead mendahului fasa; lag mengikutinya. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: fungsi transfer loop tertutup G/(1+GH). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (fungsi transfer loop tertutup G/(1+GH)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; kerangka kerja terkait: fungsi transfer loop tertutup G/(1+GH)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: MATLAB/Simulink memodelkan dan mensimulasikan kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem fungsi transfer loop tertutup G/(1+GH) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag dengan pakem Routh-Hurwitz membaca kestabilan tanpa memfaktorkan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: MATLAB/Simulink memodelkan dan mensimulasikan kendali; dimensi hitung terkait: ruang keadaan melengkapi fungsi transfer</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Rekayasa Sistem Kendali — kompensator lead mendahului fasa; lag mengikutinya. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: fungsi transfer loop tertutup G/(1+GH). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem MATLAB/Simulink memodelkan dan mensimulasikan kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Rekayasa Sistem Kendali. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: kompensator: PID dan Lead-Lag dengan pakem ruang keadaan melengkapi fungsi transfer; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
